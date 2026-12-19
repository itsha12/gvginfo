"""Execution of a play, read the same way for both teams (REDESIGN 2.12; R-299, R-572, R-621).

How a play was carried out over the whole play (R-710), for the team that makes the play ("own") and for the players it meets
("their"), each side by the same measures, so that the enemy's execution is scored as ours is (R-299) and is never
offered as a fix. A record kept beside the plays (`flag_cost[rid].execution`, one entry a play id): it tells no play
and changes none.

The window is the whole play, from its start to its end (R-710; before it, the first 20 s); nothing under EXEC_MIN_S. A
team held in its base is read on the first HOLD_FIRST_S of the hold as well (`first`, R-621). Each kill attempt is to
be read to its own outcome (stage X2), so execution stays read before the result (R-299). Who is read: the players the play names (`who`, a split
or its defence), else the team's main team at the second the play is told; against them, every enemy player in the
same fight as one of them in the window (`Moments.linked`, the one reading of who is in which fight, R-464). A play
whose players meet nobody has `n[1]` 0 and its measures say only what it did on its own (a run, a stand-off).

Measures (MEASURES: key, the direction a higher value should go for the team doing it, what it is in a player's words).
Amounts by players are a living player a 10 s; counts are the group's a 10 s; shares are 0 to 1, blank where there is
nothing to take a share of (a blank that means "no damage dealt", not a fault, R-460).

Sources: the replay's damage, heal and interrupt events; degen, which the replay records as no damage, from gvg.report
(`degen.py`, R-638, R-649: in the damage on their players, the shares and the damage on their NPCs, and shown apart);
`pressure.py` (kiting, baits, knockdowns, disables, cast prevention); the event layer (`eventlayer.py`: strips and wasted strips, time spent Blind, hexes kept up, hex
removal); the usual damage of each role (`eventlayer.usual_dps`, the role's measured middle).
The team's own care, read with `forensics.py` on the play's window (the measurements of a death, asked of a play):
casts into a ready interrupt (`Forensics.casting`), attacks made while Blind, and damage taken off a shield set while
not casting (`Forensics.sets_damage`).
Energy taken from their players (R-685, R-692: whom a Mesmer drains, their monks or their midline, is execution and no
decision): `energy.denial`, the points taken by Energy Surge, Energy Burn, Mind Wrack, Power Leak, Shame, Guilt and
Malaise, and the share of them taken from their backline monks.
Carried from the old engine's execution nodes (stage X1, REDESIGN.md "Execution"): spike spread and spikes on healers
(the event layer's spikes), casts while Dazed (`Forensics.casting`), Blind on their frontline and defensive Blind, the
right strip and the worth stripped, the right hex removed (the event layer, valued against what was in range,
`eventlayer.valued`), time their players spent Crippled (control on a runner), and the share of our speed and escape
skills off recharge as the play starts (a split's escapes at a collapse).
Not read here yet (stage X2): what a prot did (R-636); how well a monk spends his energy (R-704); the spike package (R-708).

The faults (stage X4; R-713 to R-715): `deaths` keeps every death of a player with the checked chances his team missed (`flag_cost[rid].deaths`), each
play's record names the deaths that fell inside it for its own players and for the enemy it met (`deaths`), and `say_death` and `say_faults` say them.

The sum (the catalogue's stage 4; R-734): every kill attempt carries its `ledger`, each part of "a death is a sum" a measured amount (health at the start,
what landed by kind, what was healed, health at the end, what the parts leave over; what was stopped before it landed from gvg.report's recap), and every
missed chance what it would have stopped or added. `pressure` keeps the pressure attempts beside the spikes (R-741, R-749: a player kept in danger for a
while; it reads every death with no spike, in place of the heaviest 2 s). Each play's record names the attempts made inside it, so question 3 is read
attempt by attempt (R-732, `say_q3`), with the enemy's credit apart (R-733). `even_rows` keeps the even 8v8's execution-only rows (R-731).

The readings from positions (the catalogue's stage 5; R-724, R-735, R-741, R-746, R-803, R-804): `positions` keeps the faults tied to no kill attempt
(Flail lock, standing in area damage from the third hit, should have kited), listed on the play's row (R-745); `position_parts` adds to every kill attempt
the target's place against his own front line (too deep), the monk who followed a too-deep player, the attack's snared frontline (a why) and the crits
that landed on him while moving (context). The cut-offs come from the data (`cases.py positions`).

Usage:  python3 execution.py <report id> [m:ss]            the execution record of a match's plays (from the second given)
        python3 execution.py attempts <report id> [m:ss]   every kill attempt in sentences
        python3 execution.py pressure <report id> [m:ss]   every pressure attempt in sentences
        python3 execution.py even <report id> [m:ss]       the even 8v8s' rows: both teams read as trying to kill (question 3)
        python3 execution.py deaths <report id> [m:ss]     every death with the checked chances his team missed
        python3 execution.py positions <report id> [m:ss]  the readings from positions (stage 5): Flail lock, area damage, should have kited, each attempt's place"""
import bisect, collections, sys
from common import SPIKE_BURST, backline_monk
from integrity import hall_npc

EXEC_MIN_S = 6              # a play shorter than this has no execution read
HOLD_FIRST_S = 20           # a team held in its base is also read on the first seconds of the hold, against what it then loses (R-621), kept as "first"
# The stretch a play's execution is read on is the whole play, from its start to its end (R-710: "Read it over the whole play"), not its first 20 s.
# Each kill attempt is read to its own outcome in the attempt record (REDESIGN.md "Execution", stage X2), which keeps execution read before the result (R-299).
EXEC_STEP = 2               # who meets whom is read every other second, as the fights are

MEASURES = (
    ("dmg", +1, "damage on their players, hits and degen, a living player a 10 s"),
    ("dmg_v_usual", +1, "the hits in that damage against the usual of the players alive (1.0 is the usual; the usual is of hits)"),
    ("healer_share", 0, "share of that damage on their backline monks (offence or defence: no direction, R-304)"),
    ("focus", 0, "share of that damage on the one player hit most"),
    ("spikes", +1, f"bursts of {SPIKE_BURST[0]} or more on one player inside {SPIKE_BURST[1]:.0f} s, a 10 s"),
    ("interrupts", +1, "interrupts landed, a 10 s"),
    ("interrupts_on_healers", +1, "interrupts landed on their backline monks, a 10 s"),
    ("knockdowns", +1, "knockdowns landed, a 10 s"),
    ("knockdowns_on_casting", +1, "knockdowns landed on a player who was casting, a 10 s"),
    ("disable", +1, "skill-seconds disabled on them (Complicate, Power Lock, Power Block, Blackout), a 10 s"),
    ("castprev", +1, "casts of theirs punished by Shame, Guilt or Diversion, a 10 s"),
    ("degen", +1, "degen landed on their players, health a living player a 10 s (gvg.report's, in the damage above too)"),
    ("kite", +1, "seconds their melee chased without hitting (kiting and pre-kiting), a 10 s"),
    ("baits", +1, "their interrupts thrown at a cancelled cast, a 10 s"),
    ("strips", +1, "useful strips (a prot off a player under attack, or an enchantment off their midline or frontline), a 10 s"),
    ("strips_wasted", -1, "strips that removed nothing, a 10 s"),
    ("blind_secs", +1, "seconds their physical attackers spent Blind, a 10 s"),
    ("hex_secs", +1, "hex-seconds kept on them, a 10 s"),
    ("hex_removed", +1, "hexes removed from our own players, a 10 s"),
    ("npc_dmg", 0, "damage on their NPCs, a living player a 10 s"),
    ("npc_heal", 0, "healing on our own NPCs, a 10 s"),
    ("into_ready", -1, "casts of a skill worth interrupting by a backline monk, started with an enemy interrupt ready and in range, and interrupted, a 10 s (R-743)"),
    ("blind_attacks", -1, "attacks made while Blind, a 10 s"),
    ("off_shield", -1, "share of the damage taken that landed on a player off his shield set and not casting (players who carry a shield set)"),
    ("drain", +1, "energy taken from their players (Energy Surge, Energy Burn, Mind Wrack, Power Leak, Shame, Guilt, Malaise), points a 10 s"),
    ("drain_on_monks", 0, "share of that energy taken from their backline monks (offence or defence: no direction, R-692)"),
    # carried from the old engine's execution nodes (REDESIGN.md "Execution", stage X1; R-290; those nodes were retired, R-894), so nothing it measured is lost
    ("spike_spread", -1, "how far apart the big hits of a spike landed, seconds, the middle spike (off-timed spikes, R-701)"),
    ("spikes_on_healers", 0, "share of the spikes on their healers (offence or defence: read against the play's job, R-709)"),
    ("dazed_casts", -1, "casts started while Dazed, a 10 s"),
    ("blind_front_secs", +1, "seconds their frontline spent Blind, a 10 s"),
    ("blind_def_secs", +1, "seconds Blind on players who had just hit our healers (defensive Blind), a 10 s"),
    ("strip_right", +1, "share of the strips that took the most valuable enchantment in range"),
    ("strip_value", +1, "worth of the enchantments stripped (their measured output a second), a 10 s"),
    ("hex_right", +1, "share of the hex removals that took the most costly hex in range off our players"),
    ("cripple_secs", +1, "seconds their players spent Crippled, a 10 s (on a flag runner, the control the old run node read)"),
    ("escapes_ready", +1, "share of the speed and escape skills on our bars off recharge as the play starts"),
    # gvg.report's interrupt attempts (R-639; checked against the replays, R-707: 2,006 of 2,011 of its hits are interrupts the replays record)
    ("intr_tried", +1, "targeted interrupts thrown at them, landed or missed, a 10 s (gvg.report's attempts)"),
    ("intr_missed_share", -1, "share of those that missed"),
    ("intr_slow_share", -1, "share of those that missed because the cast finished first (thrown late)"),
    # converting an advantage, the res and giving ground (R-712, R-557), and environment areas (R-314)
    ("spike_kill_share", +1, "share of our spikes on them that killed (the conversion of an advantage into kills)"),
    ("res_tried", 0, "resurrection casts started on our dead, a 10 s"),
    ("res_first_s", -1, "seconds from the start of the play to our first res cast, where a player of ours lay dead at its start"),
    ("res_stopped_share", -1, "share of our res casts interrupted or cancelled"),
    ("ground_back", 0, "how far our group fell back towards our own pit over the first 20 s, game units (negative: it advanced)"),
    ("water_share", +1, "share of our time in the flag stand area spent in its healing water (halls with water labelled: Druid's Isle, R-314)"),
    # target choice against the play's objective (R-702, R-709): blank where the job is neither to kill nor to hold
    ("disrupt_right", +1, "share of our knockdowns and interrupts on the right players for the job (to kill: their backline monks; to hold: their damage dealers)"),
    ("dmg_on_front", -1, "share of our damage on their frontline when the job is to kill (warriors take less and stop only offence, R-702)"),
)


def objective(p):
    """The objective a play's target choice is read against (R-709): "offence" where its job is to kill, "defence" where it is to hold, survive, defend a
    split or be held in base, else None (a flag to get in, NPCs to take, ground: no target is right or wrong by the job alone). Read from the job's words."""
    import re
    j = (p.get("job") or "").strip()
    if p.get("play") == "pinned": return "defence"
    if re.match(r"(Kill|Turn the extra player into a kill|Take NPCs or kills|Concede the boost for kills)", j): return "offence"
    if re.match(r"(Hold|Survive|Delay|No deaths|Lose no player|Reach cover|Keep them busy)", j): return "defence"
    return None
KEYS = tuple(k for k, _, _ in MEASURES)
SIGN = {k: s for k, s, _ in MEASURES}
WORDS = {k: w for k, _, w in MEASURES}


class Exec:
    """One match's events laid out for windows. `side(X, Y, t0, t1)`: what the players X did to the players Y."""

    def __init__(self, M, rid):
        import pressure as PR, eventlayer as EL
        from phases import healer, line
        self.line = line
        self.M, self.m, self.rid = M, M.m, rid
        m = self.m
        self.PR, self.prr = PR, PR.record(rid)
        self.R = EL.records(rid)
        self.V = EL.load_values()
        self.usual = {}
        for a in m.PL:
            cl = "healer" if healer(m, a) else ("frontline" if line(m, a) == "frontline" else "midline")
            self.usual[a] = EL.usual_dps(self.V, m.roles.get(a), cl) or 0.0
        self.healer = {a for a in m.PL if healer(m, a)}
        self.monk = {a for a in m.PL if backline_monk(m, a)}       # the backline monks alone, by their bars (R-698): a healing Ritualist is no monk for energy (R-699)
        self.agent = {(m.tag[m.team(a)], m.roles[a]): a for a in m.PL}
        pl = set(m.PL)
        self.dm, self.dm_npc, self.hl_npc = [], [], []
        for r in m.o["ev"]:
            if r[0] is None or r[1] not in ("dm", "hl") or not isinstance(r[2], int) or not isinstance(r[3], int) or max(r[2], r[3]) >= len(m.A): continue
            n = r[5] if len(r) > 5 and isinstance(r[5], (int, float)) else 0
            if n <= 0 or r[2] not in pl: continue
            if r[1] == "dm":
                if r[3] in pl and m.team(r[3]) != m.team(r[2]): self.dm.append((r[0] / 10, r[2], r[3], n))
                elif hall_npc(m.A[r[3]]) and m.A[r[3]].get("team") not in (None, m.team(r[2])): self.dm_npc.append((r[0] / 10, r[2], r[3], n))
            elif hall_npc(m.A[r[3]]) and m.A[r[3]].get("team") == m.team(r[2]): self.hl_npc.append((r[0] / 10, r[2], r[3], n))
        # Degen is damage too (R-638, R-649): gvg.report's, by the player it credits (degen.py). It counts in the amounts and the shares; a spike is still read
        # from the hits, and so is the damage against the roles' usual until the usual itself takes degen in (eventlayer.py, at the rebuild).
        self.dg, self.dg_npc = [], []
        for tg, v in m.degen().rows.items():
            for u, n, src, _ in v:
                if src not in pl or tg >= len(m.A): continue
                if tg in pl and m.team(tg) != m.team(src): self.dg.append((u, src, tg, n))
                elif hall_npc(m.A[tg]) and m.A[tg].get("team") not in (None, m.team(src)): self.dg_npc.append((u, src, tg, n))
        for L in (self.dm, self.dm_npc, self.hl_npc, self.dg, self.dg_npc): L.sort(key=lambda x: x[0])
        self._t = {id(L): [x[0] for x in L] for L in (self.dm, self.dm_npc, self.hl_npc, self.dg, self.dg_npc)}
        self.intr = sorted((i[0] / 10, i[1], i[3]) for i in (m.o.get("interrupts") or []) if i[0] is not None and i[1] in pl and i[3] in pl)
        import forensics, energy
        self.F = forensics.Forensics(rid, m)
        self.F._prr = self.prr                                 # the pressure record, for the skills the enemy disabled (`Forensics._disables`)
        self.den = [(t, a, b, e) for t, a, b, _, e, _ in energy.denial(m) if e]      # energy taken by an enemy skill (R-685): (second, by, on, points)
        self.blind = collections.defaultdict(list)             # player -> [(from, to)] Blind on him
        for e in m.o.get("effects") or []:
            if e[2] == "c" and e[7] == "blind" and e[0] is not None and e[5] in pl: self.blind[e[5]].append((e[0] / 10, e[1] / 10 if e[1] is not None else 1e9))
        self.ia = sorted((r[0] / 10, r[2], r[4], r[5], r[6], r[3]) for r in (m.extras().o.get("attempts") or []) if r[0] is not None)   # (second, by, on, hit, read, skill)
        self.crip = collections.defaultdict(list)              # player -> [(from, to)] Crippled
        for e in m.o.get("effects") or []:
            if e[2] == "c" and e[7] == "crippled" and e[0] is not None and e[5] in pl: self.crip[e[5]].append((e[0] / 10, e[1] / 10 if e[1] is not None else 1e9))
        from common import skill_row
        self.speed = {}                                        # player -> [(skill id, recharge)] his speed and escape skills (Increased Movement Speed)
        for a in m.PL:
            L = []
            for sid in m.A[a].get("bar") or []:
                r = skill_row(sid, m.sk(sid)) if sid else None
                if r and "Increased Movement Speed" in (r.get("causes") or []): L.append((sid, float(r.get("recharge") or 0)))
            self.speed[a] = L
        self.cf = collections.defaultdict(list)                # (player, skill) -> the seconds a cast of it finished
        for r in m.o["ev"]:
            if r[0] is not None and r[1] == "cf" and r[2] in pl and len(r) > 4: self.cf[(r[2], r[4])].append(r[0] / 10)
        EL.valued(self.R, self.V)                              # each strip and hex removal against the best it had in range (step 2a)
        self.att = collections.defaultdict(list)               # player -> the seconds he attacked
        for r in m.o["ev"]:
            if r[0] is not None and r[1] == "at" and r[2] in pl: self.att[r[2]].append(r[0] / 10)
        for a in self.att: self.att[a].sort()
        self.hl = collections.defaultdict(list)                # player -> [(second, healer, amount)] healing that landed on him
        for r in m.o["ev"]:
            if r[0] is not None and r[1] == "hl" and r[3] in pl and len(r) > 5 and isinstance(r[5], (int, float)) and r[5] > 0: self.hl[r[3]].append((r[0] / 10, r[2], r[5]))
        for a in self.hl: self.hl[a].sort(key=lambda x: x[0])
        self.recaps = [r for r in (m.extras().o.get("recaps") or []) if r.get("who") in pl and r.get("t") is not None]      # gvg.report's recaps of deaths and survived spikes (R-636)
        self._per = None

    def per_use(self, a, sid):
        """What a cast of skill sid gave player a on average this match, by gvg.report's summary (R-734: the amount beside a missed chance, measured, not
        priced): {"casts", "healing", "stopped", "damage"} a cast, or None where he never cast it. A monk's healing and prevention from the file beside
        the replay as `casting.py` reads it (Divine Favor in, overhealing out); a skill's damage from the match summary (`data/matches`: checked against the
        replays' own hits, R-707, on 14 matches: a player's total is the replay's, median ratio 1.00, and the skills hold a median 55% of it, the rest
        plain attacks). Aegis, Protective Spirit and Aura of Stability stop nothing in gvg.report's figures (R-704 c): `unmeasured`, never a nought."""
        if self._per is None:
            import casting, eventlayer as EL
            self._per = {}
            for h, row in casting.record(self.m, self.rid)["monks"].items():
                for nm, n, _e, healed, _o, prevented, _b in row["skills"]:
                    if n: self._per[(int(h), nm)] = {"casts": n, "healing": round(healed / n), "stopped": round(prevented / n), **({"unmeasured": True} if nm in casting.APART else {})}
            by_name = {p.get("n"): p for p in EL._match_players(self.rid)}
            for a_ in self.m.PL:
                for k, v in ((by_name.get(self.m.A[a_].get("n")) or {}).get("sk") or {}).items():
                    if v and v[0] and v[1]: self._per.setdefault((a_, self.F.sname(int(k))), {"casts": v[0]})["damage"] = round(v[1] / v[0])
        return self._per.get((a, self.F.sname(sid) if isinstance(sid, int) else sid))

    def caught(self):
        """The match's casts into a ready interrupt as R-743 counts them (`caught`), read once."""
        if getattr(self, "_caught", None) is None: self._caught = caught(self)
        return self._caught

    def _cut(self, L, t0, t1):
        T = self._t[id(L)]
        return L[bisect.bisect_left(T, t0):bisect.bisect_left(T, t1)]

    def side(self, X, Y, t0, t1, obj=None):
        """What the players X did to the players Y in [t0, t1): one dict of MEASURES, or None where no player of X is alive in it. obj: the objective of X's
        play (`objective`), for target choice."""
        M, m = self.M, self.m
        X, Y, secs = set(X), set(Y), t1 - t0
        if not X or secs <= 0: return None
        tm = m.team(next(iter(X)))
        ps = sum(1 for u in range(int(t0), int(t1)) for a in X if M.AL[a][min(u, M.T)])
        if not ps: return None
        g10, p10 = (lambda v: round(10.0 * v / secs, 2)), (lambda v: round(10.0 * v / ps, 1))
        by_t = collections.defaultdict(list)
        for t, a, b, n in self._cut(self.dm, t0, t1):
            if a in X and b in Y: by_t[b].append((t, n))
        hit_tot = sum(n for v in by_t.values() for _, n in v)
        on = collections.Counter({b: sum(n for _, n in v) for b, v in by_t.items()})      # target -> damage on him, hits and degen
        dg_tot = 0.0
        for t, a, b, n in self._cut(self.dg, t0, t1):
            if a in X and b in Y: on[b] += n; dg_tot += n
        tot = hit_tot + dg_tot
        usual = sum(self.usual[a] for u in range(int(t0), int(t1)) for a in X if M.AL[a][min(u, M.T)])
        spikes = 0
        for v in by_t.values():
            i = 0
            while i < len(v):
                j, s = i, 0.0
                while j < len(v) and v[j][0] <= v[i][0] + SPIKE_BURST[1]: s += v[j][1]; j += 1
                if s >= SPIKE_BURST[0]: spikes += 1; i = j
                else: i += 1
        intr = [(a, b) for t, a, b in self.intr if t0 <= t < t1 and a in X and b in Y]
        tw = self.PR.team_window(self.prr, X, Y, t0, t1)
        tag, ftag = m.tag[tm], m.tag[3 - tm]
        xr, yr = {m.roles[a] for a in X}, {m.roles[a] for a in Y}
        ov = lambda s0, s1: max(0.0, min(s1, t1) - max(s0, t0))
        R = self.R
        F = self.F
        sd = F.sets_damage(tm, t0, t1, who=sorted(X))["measures"]
        blind_att = sum(1 for a in X for t in self.att[a][bisect.bisect_left(self.att[a], t0):bisect.bisect_left(self.att[a], t1)] if any(s0 <= t <= s1 for s0, s1 in self.blind.get(a, ())))
        dn = [(b, e) for t, a, b, e in self.den if t0 <= t < t1 and a in X and b in Y]
        dn_tot = sum(e for _, e in dn)
        import statistics
        sp = [r for r in R.get("spikes", ()) if t0 <= r["t"] < t1 and r["team"] == tag and r["target"] in yr]
        cs = [F.casting(a, t0, t1)["measures"] for a in X]
        st_ = [r for r in R.get("strips", ()) if t0 <= r["t"] < t1 and r["team"] == tag and r["by"] in xr]
        st_a = [r for r in st_ if r.get("available")]
        hr = [r for r in R.get("hex_removals", ()) if t0 <= r["t"] < t1 and r["team"] == tag and r["by"] in xr and r.get("available")]
        bl = [b for b in R.get("blinds", ()) if b["team"] == tag and b["target"] in yr]
        esc = [(a, sid, rc) for a in X for sid, rc in self.speed.get(a, ())]
        ready = sum(1 for a, sid, rc in esc if not any(t0 - rc < u <= t0 for u in self.cf.get((a, sid), ())))
        ia = [r for r in self.ia if t0 <= r[0] < t1 and r[1] in X and r[2] in Y]
        ia_miss = [r for r in ia if not r[3]]
        rs = [c for a in X for c in F._by_agent.get(a, ()) if t0 <= c[2] < t1 and c[5] is not None and c[5] in m.PL and c[5] != a
              and m.team(c[5]) == tm and not F.alive(c[5], c[2])]
        dead0 = any(not M.AL[a][min(int(t0), M.T)] for a in M.st.players[tm])
        g0, g1 = [a for a in X if M.AL[a][min(int(t0), M.T)]], [a for a in X if M.AL[a][min(int(t0) + 20, int(t1), M.T)]]
        pit = M.st.geo.pit.get(tm) if hasattr(M.st, "geo") else None
        from state import d as _d
        c0, c1 = (M.st.centroid(g0, int(t0)) if g0 else None), (M.st.centroid(g1, min(int(t0) + 20, int(t1))) if g1 else None)
        wa = self.water_share(X, t0, t1)
        kd_on = [k[2] for k in (m.o.get("knockdowns") or []) if k[0] is not None and t0 * 10 <= k[0] < t1 * 10 and k[1] in X and k[2] in Y]
        dis = kd_on + [b for _, b in intr]
        right = (lambda b: b in self.monk) if obj == "offence" else (lambda b: b not in self.healer) if obj == "defence" else None
        front = {b for b in Y if self.line(m, b) == "frontline"}
        out = {
            "dmg": p10(tot),
            "dmg_v_usual": round(hit_tot / usual, 2) if usual > 0 else None,
            "healer_share": round(sum(n for b, n in on.items() if b in self.healer) / tot, 2) if tot else None,
            "focus": round(max(on.values()) / tot, 2) if tot else None,
            "spikes": g10(spikes),
            "interrupts": g10(len(intr)),
            "interrupts_on_healers": g10(sum(1 for _, b in intr if b in self.healer)),
            "knockdowns": g10(tw["knockdowns"]),
            "knockdowns_on_casting": g10(tw["knockdowns_on_casting"]),
            "disable": g10(tw["disable_skill_secs"]),
            "castprev": g10(tw["castprev_triggered"]),
            "degen": p10(dg_tot),
            "kite": g10(tw["kite_secs"] + tw["prekite_secs"]),
            "baits": g10(tw["baits"]),
            "strips": g10(sum(1 for s in R.get("strips", ()) if t0 <= s["t"] < t1 and s["team"] == tag and s["by"] in xr and s.get("useful"))),
            "strips_wasted": g10(sum(1 for s in R.get("strips_wasted", ()) if t0 <= s["t"] < t1 and s["team"] == tag and s["by"] in xr)),
            "blind_secs": g10(sum(ov(b["t"], b["end"]) for b in R.get("blinds", ()) if b["team"] == tag and b.get("attacker") and b["target"] in yr)),
            "hex_secs": g10(sum(ov(h["t"], h["t"] + (h.get("secs") or 0)) for h in R.get("hexes", ()) if h["team"] == ftag and h["target"] in yr)),
            "hex_removed": g10(sum(1 for h in R.get("hex_removals", ()) if t0 <= h["t"] < t1 and h["team"] == tag and h["by"] in xr and h.get("removed"))),
            "npc_dmg": p10(sum(n for t, a, b, n in self._cut(self.dm_npc, t0, t1) if a in X) + sum(n for t, a, b, n in self._cut(self.dg_npc, t0, t1) if a in X)),
            "npc_heal": g10(sum(n for t, a, b, n in self._cut(self.hl_npc, t0, t1) if a in X)),
            "into_ready": g10(sum(1 for c in self.caught() if c["monk"] and c["id"] in X and t0 <= c["t"] < t1)),       # R-743: only an interrupted cast of a listed skill by a backline monk (`caught`)
            "blind_attacks": g10(blind_att),
            "off_shield": sd["off_shield_share"] if sd["taken"] > 1 else None,
            "drain": g10(dn_tot),
            "drain_on_monks": round(sum(e for b, e in dn if b in self.monk) / dn_tot, 2) if dn_tot else None,
            "spike_spread": round(statistics.median(r["spread_s"] for r in sp), 2) if sp else None,
            "spikes_on_healers": round(sum(1 for r in sp if r["target_class"] == "healer") / len(sp), 2) if sp else None,
            "dazed_casts": g10(sum(c.get("while_dazed", 0) for c in cs)),
            "blind_front_secs": g10(sum(ov(b["t"], b["end"]) for b in bl if b["target_class"] == "frontline")),
            "blind_def_secs": g10(sum(ov(b["t"], b["end"]) for b in bl if b.get("defensive"))),
            "strip_right": round(sum(1 for r in st_a if r.get("right_target")) / len(st_a), 2) if st_a else None,
            "strip_value": g10(sum(r.get("value") or 0 for r in st_)),
            "hex_right": round(sum(1 for r in hr if r.get("right_hex")) / len(hr), 2) if hr else None,
            "cripple_secs": g10(sum(ov(s0, s1) for b in Y for s0, s1 in self.crip.get(b, ()))),
            "escapes_ready": round(ready / len(esc), 2) if esc else None,
            "spike_kill_share": round(sum(1 for r in sp if r.get("killed")) / len(sp), 2) if sp else None,
            "res_tried": g10(len(rs)),
            "res_first_s": round(min(c[2] for c in rs) - t0, 1) if rs and dead0 else None,
            "res_stopped_share": round(sum(1 for c in rs if c[4] in ("interrupted", "cancelled")) / len(rs), 2) if rs else None,
            "ground_back": round(_d(c1, pit) - _d(c0, pit), 0) * -1 if pit and c0 and c1 else None,
            "water_share": wa,
            "intr_tried": g10(len(ia)),
            "intr_missed_share": round(len(ia_miss) / len(ia), 2) if ia else None,
            "intr_slow_share": round(sum(1 for r in ia_miss if r[4] == "finished") / len(ia), 2) if ia else None,
            "disrupt_right": round(sum(1 for b in dis if right(b)) / len(dis), 2) if right and dis else None,
            "dmg_on_front": round(sum(n for b, n in on.items() if b in front) / tot, 2) if obj == "offence" and tot else None,
        }
        return out

    def water_share(self, X, t0, t1):
        """R-314: of X's player-seconds inside the hall's labelled flag stand area, the share inside a labelled Water area; None where the hall has none."""
        H = self.M.hall
        if H is None or not getattr(H, "labels", None): return None
        water = [l["pts"] for l in H.labels if l.get("kind") == "area" and l.get("type") == "Water"]
        stand = [l["pts"] for l in H.labels if l.get("kind") == "area" and l.get("type") == "Flag stand area"]
        if not water or not stand: return None
        def inside(pt, poly):
            x, y, c = pt[0], pt[1], False
            for i in range(len(poly)):
                (x1, y1), (x2, y2) = poly[i], poly[i - 1]
                if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
            return c
        n = w = 0
        for u in range(int(t0), int(t1), 2):
            for a in X:
                if not self.M.AL[a][min(u, self.M.T)]: continue
                pt = self.M.st.pos(a, u)[0]
                if not pt or not any(inside(pt, s) for s in stand): continue
                n += 1; w += any(inside(pt, s) for s in water)
        return round(w / n, 2) if n else None

    def players(self, p):
        """The players a play's execution is read for, and the enemy players they meet in its window: (X, Y, t0, t1), or None where the play is too short."""
        M, m = self.M, self.m
        tm, t0 = p["tm"], int(p["t0"])
        t1 = min(int(p["t1"]), M.T)                              # the whole play (R-710)
        if t1 - t0 < EXEC_MIN_S: return None
        X = [self.agent[(m.tag[tm], r)] for r in (p.get("who") or ()) if (m.tag[tm], r) in self.agent]
        if not X: X = [a for a in M.main_team(tm, t0) if M.AL[a][t0]] or [a for a in M.st.players[tm] if M.AL[a][t0]]
        Y = set()
        for u in range(t0 - t0 % EXEC_STEP, t1 + 1, EXEC_STEP):
            if u > M.T: break
            live = [a for a in X if M.AL[a][u]]
            for b in M.st.players[3 - tm]:
                if b not in Y and M.AL[b][u] and any(M.linked(a, b, u) for a in live): Y.add(b)
        return X, sorted(Y), t0, t1

    def play(self, p):
        w = self.players(p)
        if w is None: return None
        X, Y, t0, t1 = w
        obj = objective(p)
        own = self.side(X, Y, t0, t1, obj)
        if own is None: return None
        out = {"s": t1 - t0, "n": [len(X), len(Y)], "objective": obj, "own": own, "their": self.side(Y, X, t0, t1) if Y else None}
        if p.get("play") == "pinned" and t1 - t0 > HOLD_FIRST_S:          # R-621: the first seconds of a hold read against what the team then loses
            f1 = t0 + HOLD_FIRST_S
            out["first"] = {"s": HOLD_FIRST_S, "own": self.side(X, Y, t0, f1, obj), "their": self.side(Y, X, t0, f1) if Y else None}
        return out


# ------------------------------------------------------------------ the kill attempt (stage X2; R-701, R-703, R-708, R-710, R-711, R-713)
ATT_BEFORE_S = 3            # a strip, pressure on his monks or a prot this long before the spike's first big hit belongs to the attempt (Claude's draft: the window
                            # in which each part counts as "together" is measured in stage X3 from these records, R-708; this only bounds what is kept)
ATT_AFTER_S = 8             # an attempt is read to the target's death, or this long after its first hit where he lives (the old spike reading's 8 s)
from forensics import CHANCE_S, PRESSED, REACT_S, DEEP_WOUND_SHARE, DEEP_WOUND_MAX, DANGER_HP, SPIKE_DMG, SPIKE_S, _act, cast_s, outcome, danger_line_words   # a monk's chance to prot or heal, when he is busy (R-711) and the time to react (R-716): one reading, in forensics.py
MISSED_KINDS = (            # each kind of missed chance (R-713), the side that missed it, and its words; stage X3 checks each on unseen matches
    ("prot", "defence", "a prot ready on a monk in reach who was not busy, not cast on the target"),
    ("heal", "defence", "a heal ready on a monk in reach with energy, who was not busy, not cast on the target before the outcome"),
    ("interrupt", "defence", "a spike skill cast with an interrupt of ours ready and in range, and it went off (on a spike of 400 or more only, R-805)"),
    ("strip", "attack", "a prot on the target with a strip of ours ready and in range, and none came"),
    ("pressure", "attack", "an interrupt of ours ready on one of their monks in reach of the target, and none landed on their monks"),
    ("let through", "attack", "a prot or heal for the target on the list of skills worth interrupting that landed, with an interrupt of ours ready, in reach and with time to react (on a spike of 400 or more only, R-850)"),
)


# Interrupts that can be thrown on demand at a cast, by what they can stop (from each skill's own text, read once): "spell" (a spell or chant), "attack" or
# "any". Skills that interrupt only on a condition the thrower does not choose at the moment (a critical hit, Burning, a Deep Wound, a condition on the
# target, a hex or stance already up, an area or spirit) are not a chance to interrupt a given cast and are left out.
CONDITIONAL = {"Clumsiness", "Panic", "Keystone Signet", "Spinal Shivers", "Rust", "Maelstrom", "Thunderclap", "Dwarven Battle Stance", "Choking Gas",
               "Wailing Weapon", "Shivers of Dread", "Teinai's Wind", "Critical Chop", "Agonizing Chop", "Disrupting Throw", "Disrupting Accuracy",
               "Warmonger's Weapon", "Dissonance", "Anthem of Disruption", "Lyssa's Haste", "Wandering Eye", "Disrupting Lunge"}
MELEE_R = 250               # an interrupting melee attack reaches this far (adjacent, with a step)


def intr_kind(sd):
    """What an interrupt skill can stop when thrown at a cast: "spell", "attack", "any", or None where it is not thrown on demand. A tagged skill is read
    from the tags (they catch Disrupting Chop, whose skill data lacks "Interrupt", and leave out Exhausting Assault, R-774); an untagged one from its own
    text as before (CONDITIONAL)."""
    import re
    name = (sd.get("name") or "").replace(" (PvP)", "")
    t = tags().get(name)
    if t is not None:                                      # a tagged skill is read from the reviewed tags (stage 3): its reach, and whether it is thrown on demand (R-774, R-757, R-759)
        if not t.get("interrupt") or t.get("not_interrupt") or t.get("interrupt_on_demand") is False: return None
        return {"spell only": "spell", "attack only": "attack", "any action": "any"}[t["interrupt"]]
    if "Interrupt" not in (sd.get("causes") or []) or name in CONDITIONAL: return None
    d = " ".join(x for x in re.split(r"(?<=\.)\s", sd.get("desc") or "") if "nterrupt" in x or "disrupt" in x)
    if re.search(r"casting a spell|spell-casting|cast spells", d): return "spell"
    if re.search(r"is attacking|attacking foe", d): return "attack"
    return "any"


def can_stop(sd_i, sd_c):
    """Can interrupt skill sd_i stop a cast of sd_c?"""
    k = intr_kind(sd_i)
    if k is None: return False
    ty = sd_c.get("type") or ""
    if k == "spell": return "Spell" in ty or "Chant" in ty
    if k == "attack": return "Attack" in ty
    return True


# How long an interrupt takes to land once thrown (R-750): a spell or signet its cast time; an attack skill half its stated activation, or half its weapon's
# swing where it states none (knowledge/mechanics.md, Attack speed and timing: the hit lands halfway; Weapons for the swings). So Distracting Shot and Savage Shot a
# quarter second: arrow flight is left out for now (his word).
SWING = {"Hammer": 1.75, "Scythe": 1.5, "Spear": 1.5, "Bow": 2.025}       # every other attack 1.33 (axe, sword, daggers)


ARROW_FLIGHT_S = 0.2        # R-814: an arrow's flight, added to a bow interrupt's own time ("Let's set a 0.2s flight time to start"): Distracting Shot and Savage Shot 0.45 s


def intr_time(sd):
    ty, a = sd.get("type") or "", cast_s(sd)
    if "Attack" in ty: return (a or next((v for k, v in SWING.items() if k in ty), 1.33)) / 2 + (ARROW_FLIGHT_S if "Bow" in ty else 0)
    return a


_WORTH = {}


def worth(side):
    """The skills worth interrupting (R-727; `data/model/interrupt_worth.json`, approved by Denning, the words in main's docs/EXECUTION.md): the names on one
    side of the list ("defensive": interrupts that help us live; "offensive": that help us kill; "flag": snares on our runner). A missing file stops the reading (R-460)."""
    if not _WORTH:
        import json, os
        here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        d = json.load(open(os.path.join(here, "data", "model", "interrupt_worth.json"), encoding="utf-8"))
        for k in ("offensive", "flag", "defensive"): _WORTH[k] = frozenset(n for L in d[k].values() for n in L)
    return _WORTH[side]


_TAGS = {}


def tags():
    """The skill tags (`data/model/skill_tags.json`: what each skill in use does to the sum of a death, reviewed by Denning, R-753 to R-765), by the skill's
    name without " (PvP)". A missing file stops the reading (R-460). A skill not in it is untagged: never read as doing nothing (R-767)."""
    if not _TAGS:
        import json, os
        here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        for v in json.load(open(os.path.join(here, "data", "model", "skill_tags.json"), encoding="utf-8"))["skills"].values(): _TAGS[v["name"]] = v
    return _TAGS


def is_strip(sd):
    """Can this skill take an enchantment off a foe? The skill data lists what a skill removes without saying from whom, so a Dervish skill that spends one
    of its user's own enchantments (Wearying Strike, Pious Assault, Signet of Pious Restraint) read as a strip; the reviewed tags say which removals are
    strips, and a tagged skill is read from them: only one that strips as it is cast is a strip thrown on demand (`strip_at_once`, R-773: Mark of Insecurity,
    Order of Apostasy, Rending Aura and Well of the Profane are not). An untagged skill is read from the skill data as before."""
    t = tags().get((sd.get("name") or "").replace(" (PvP)", ""))
    if t is not None: return t.get("strip_at_once") is True          # a strip that takes an enchantment off as it is cast (R-773): not a spirit, a well, or a hex that strips later
    return "Enchantment" in (sd.get("removes") or [])


def intr_range(F, f, sd, t):
    from common import CAST_R
    ty = sd.get("type") or ""
    if "Bow" in ty: return F.bow_range(f, t)
    if "Attack" in ty and "Spear" not in ty: return MELEE_R
    return CAST_R


def _role_skills(F, a, test):
    return [(sid, F.sdata(sid)) for sid in (F.m.A[a].get("bar") or []) if sid and test(F.sdata(sid))]


def _ready(F, a, sid, sd, t, hands=True): return F.ready(a, sid, sd, t, hands)       # the one reading: forensics.Forensics.ready


def _far(d):
    """A distance, with no position read as very far; a distance of 0 (one player on the other's track sample) is a distance (round 3's mending 1, ENGINE_NOTES 48:
    `F.dist(...) or 1e9` read it as no position)."""
    return 1e9 if d is None else d


def attempts(E):
    """Every spike of both teams (`Forensics.spikes`: 400 or more on one player inside 3 s, or a burst that takes most of a hurt player's health, R-780: two
    thirds of it and 200 or more, `hurt` his health as it began) as a kill attempt, read to its own outcome (R-710): the package
    (R-708: how its big hits landed, the strip on the target, pressure on the target's monks) and the chances each side missed (R-713). A record: no play reads it."""
    import events as EV
    from common import CAST_R
    F, m = E.F, E.m
    F.casts()
    En = m.energy()
    kill_w, deaths = {}, collections.defaultdict(list)
    for e in F.ev:
        if e[1] == "dt" and e[0] / 10 < E.M.over: deaths[e[2]].append(e[0] / 10)      # the losing team recorded dying all at once as the match ends is no kill (Moments.over)
    from forensics import is_prot, is_heal
    is_intr = lambda sd: intr_kind(sd) is not None
    out = []
    for tm in (1, 2):
        mine, theirs = F.players(tm), F.players(3 - tm)
        for t, tgt, dmg, win, died, hurt in F.spikes(tm):
            end = next((d for d in deaths[tgt] if t <= d <= t + ATT_AFTER_S), t + ATT_AFTER_S)
            pk = F.pact_kill(tgt, end) if died and end < t + ATT_AFTER_S else None
            ld = EV._landing(win)
            first = ([x for x in win if x[3] >= 60] or win)[0][0]
            att = sorted({x[1] for x in win})
            near = lambda a, u: a != tgt and _far(F.dist(a, tgt, u)) <= CAST_R      # the target is not near himself (as it read before the mend of round 3, ENGINE_NOTES 48)
            # the package (R-708)
            strips = [r for r in E.R.get("strips", ()) if r["team"] == m.tag[tm] and r["target"] == m.roles[tgt] and first - ATT_BEFORE_S <= r["t"] <= end]
            srows = sorted([round(r["t"] - first, 1), tname(F, off[0]) if off else r["enchantment"], (r["skill"] or "").replace(" PvP", ""), bool(off and is_prot(F.sdata(off[0]))),
                            bool(off and is_heal(F.sdata(off[0]))), (r["skill"] or "").replace(" PvP", "") in STRIP_HITS]
                           for r in strips for off in [ench_off(E).get((tgt, round(r["t"] * 10), r["enchantment"]))])
            monks = [h for h in theirs if h in E.monk]
            pr_i = [(i[0] / 10) for i in (m.o.get("interrupts") or []) if i[0] is not None and i[3] in monks and i[1] in mine and first - ATT_BEFORE_S <= i[0] / 10 <= end]
            pr_k = [k[0] for h in monks for k in F.kds_on(h, first - ATT_BEFORE_S, end)]
            pr_d = [h for h in monks if F.has(h, "c", "dazed", first)]
            prots_up = [F.sname(e[3]) for e in m.o.get("effects") or [] if e[2] == "e" and e[5] == tgt and e[0] is not None and e[0] <= first * 10
                        and (e[1] is None or e[1] >= first * 10) and is_prot(F.sdata(e[3]))]
            on_tgt = [c for h in theirs for c in F._by_agent.get(h, ()) if F.cast_on(c, tgt) and first - ATT_BEFORE_S <= c[2] <= end]
            prot_cast = [c for c in on_tgt if is_prot(F.sdata(c[1]))]
            heal_cast = [c for c in on_tgt if is_heal(F.sdata(c[1]))]
            missed = []
            # defence: prots and heals (R-703, R-711), read at the first big hit; the monk's energy from gvg.report (out under 20, R-681: no chance)
            # A chance needs time to act (forensics.Forensics.chances, the one reading for attempts and deaths): "not healed" is never true merely because
            # he died at once; busy on a player under pressure (R-711) and out of energy (R-681) are no chance.
            missed += F.chances(tgt, first, end, {"prot": is_prot, "heal": is_heal}, monks=monks, died=bool(died and end < t + ATT_AFTER_S))
            # defence: interrupts on the spike's skills. Only a skill worth interrupting (R-727), by an interrupt that can stop that kind of skill, where the
            # cast took at least the time to react and the interrupt's own time to land (R-742, R-750: how long it took is the replay's own record of the
            # cast, so a half-cast spell, a Mesmer's fast cast and an attack skill's hit halfway through a quickened swing are read as they were), and the
            # interrupter could act once he had seen it (off recharge, hands free, his own aftercast over: R-716, the clock from the cast's start, R-748).
            sp_casts = [c for a in att for c in F._by_agent.get(a, ()) if c[5] == tgt and first - ATT_BEFORE_S <= c[2] <= end and c[1] is not None]
            went = collections.Counter()                  # every spike skill that went off or was stopped (the match report: "5 spike skills cast")
            for c in sp_casts:
                sd_c = F.sdata(c[1])
                if (sd_c.get("name") or "").replace(" (PvP)", "") not in worth("defensive"): continue
                if c[4] in ("finished", "interrupted"): went[F.sname(c[1])] += 1
                took, u = (c[3] - c[2] if c[3] is not None else None), c[2] + REACT_S
                ready = [f"{F.name(f)} {F.sname(sid)}" for f, sid in intr_ready(E, c, theirs, En)]      # the chance test, one reading (`intr_ready`); out of energy by gvg.report's model: no chance (the match report: "sufficient energy")
                tried = [r for r in E.ia if r[2] == c[0] and r[1] in theirs and c[2] - 0.5 <= r[0] <= (c[3] or c[2] + 1)]
                at = round(c[2] - first, 1)          # when the spike skill's cast started, from the first big hit (X3 compares taken and missed over the same seconds)
                if c[4] == "interrupted":
                    got = next((F.name(i[1]) + " " + F.sname(i[2]) for i in (m.o.get("interrupts") or []) if i[0] is not None and i[3] == c[0] and i[1] in theirs
                                and abs(i[0] / 10 - (c[3] if c[3] is not None else c[2])) <= .35), None)
                    missed.append({"kind": "interrupt", "side": "defence", "taken": True, "skill": F.sname(c[1]), "caster": c[0], "at": at, "done": round((c[3] if c[3] is not None else c[2]) - first, 1), "chance": False, **({"by": [got]} if got else {})})
                elif tried: missed.append({"kind": "interrupt", "side": "defence", "skill": F.sname(c[1]), "caster": c[0], "by": [F.name(r[1]) + " " + F.sname(r[5]) for r in tried][:3],
                                           "tried": [r[4] for r in tried], "at": at, "chance": True})        # thrown and missed: a chance not taken all the same, with gvg.report's read of why
                elif ready and c[4] == "finished": missed.append({"kind": "interrupt", "side": "defence", "skill": F.sname(c[1]), "caster": c[0], "by": ready[:3], "at": at, "chance": True})
            # R-816: a player who landed an interrupt on a spike skill, or threw one and missed, is asked for no other interrupt on that spike: his name comes
            # off the other casts' chances, and a cast left with nobody is no chance
            acted = {n_ for x in missed if x["kind"] == "interrupt" and (x.get("taken") or x.get("tried")) for b_ in x.get("by") or () for n_ in (F.name(f) for f in theirs) if b_.startswith(n_ + " ")}
            for x in [x for x in missed if x["kind"] == "interrupt" and x.get("chance") and not x.get("tried")]:
                x["by"] = [b_ for b_ in x["by"] if not any(b_.startswith(n_ + " ") for n_ in acted)]
                if not x["by"]: missed.remove(x)
            # attack: a strip on a prot, pressure on their monks
            if prots_up and not strips:
                ready = [f"{F.name(a)} {F.sname(sid)}" for a in mine for sid, sd in _role_skills(F, a, is_strip) if near(a, first) and _ready(F, a, sid, sd, first)]
                if ready: missed.append({"kind": "strip", "side": "attack", "by": ready[:3], "prots": prots_up, "chance": True})
            if not pr_i:
                ready = [f"{F.name(a)} {F.sname(sid)} on {F.name(h)}" for a in mine for sid, sd in _role_skills(F, a, lambda x: intr_kind(x) in ("spell", "any")) for h in monks
                         if near(h, first) and _far(F.dist(a, h, first)) <= intr_range(F, a, sd, first) and _ready(F, a, sid, sd, first)]
                if ready: missed.append({"kind": "pressure", "side": "attack", "by": ready[:3], "chance": True})
            # attack: a prot or heal for the target let through with an interrupt ready (R-850, the attack's fault by name; his four points, 2026-11-28: "Yes, I
            # agree with your four conditions"). The mirror of the defence's interrupt on a spike skill, read the same way: (1) a fault on a spike only (R-805
            # for the defence's; kept on a burst as evidence, `chance_tests`); (2) only a prot or heal for the target that landed (R-797: it finished, and
            # before he died), begun in the seconds a chance is looked for; (3) the interrupter with the skill ready, in reach and with time to react (Rule 1,
            # R-716, R-742, R-750: an interrupt that can stop that kind of skill, the cast as long as the reaction and the interrupt's own time to land, off
            # recharge, hands free, his own aftercast over, not out of energy by gvg.report's model); (4) only a skill on the list of skills worth
            # interrupting, its offensive side (R-727: the heals, prots and removal on our target). One interrupt is asked of a player on one spike (R-816):
            # a player who stopped a prot or heal for the target, or threw at one and missed, is asked for no other
            died_at = end if died and end < t + ATT_AFTER_S else None
            for c in sorted(prot_cast + heal_cast, key=lambda c: c[2]):
                sd_c = F.sdata(c[1])
                if (sd_c.get("name") or "").replace(" (PvP)", "") not in worth("offensive") or outcome(c, died_at) != "finished" or c[2] - first > CHANCE_S: continue
                took, u = (c[3] - c[2] if c[3] is not None else None), c[2] + REACT_S
                ready = [f"{F.name(a)} {F.sname(sid)}" for a, sid in intr_ready(E, c, mine, En)]
                tried = [r for r in E.ia if r[2] == c[0] and r[1] in mine and c[2] - 0.5 <= r[0] <= (c[3] or c[2] + 1)]
                row = {"kind": "let through", "side": "attack", "skill": F.sname(c[1]), "monk": m.roles[c[0]], "caster": c[0], "at": round(c[2] - first, 1), "prot": bool(is_prot(sd_c)), "chance": True}
                if tried: missed.append(dict(row, by=[F.name(r[1]) + " " + F.sname(r[5]) for r in tried][:3], tried=[r[4] for r in tried]))      # thrown and missed: a chance not taken all the same
                elif ready: missed.append(dict(row, by=ready[:3]))
            stoppers = {by[0] for c in prot_cast + heal_cast if c[4] == "interrupted" for by in [F.stopped_by(c)] if by is not None and by[0] in mine}
            acted = {F.name(a) for a in stoppers} | {n_ for x in missed if x["kind"] == "let through" and x.get("tried") for b_ in x["by"] for n_ in (F.name(a) for a in mine) if b_.startswith(n_ + " ")}
            for x in [x for x in missed if x["kind"] == "let through" and not x.get("tried")]:
                x["by"] = [b_ for b_ in x["by"] if not any(b_.startswith(n_ + " ") for n_ in acted)]
                if not x["by"]: missed.remove(x)
            # what the old kill conversion node read (knowledge/model.md, "kill conversion"), at the first big hit: state of the target, never a fault
            from state import d as _d
            S_ = E.M.st
            pos = S_.pos(tgt, int(first))[0]
            mg = S_.main_group(3 - tm, int(first)); cen = S_.centroid(mg, int(first)) if mg else None
            hp = (m.snap(tgt, round(first * 10)) or {}).get("hp")
            target_state = {"health_pct": hp, "ceiling": round(1 + S_.morale(tgt, first) / 100, 2),
                            "healers_in_range": sum(1 for h in theirs if h != tgt and h in E.healer and F.alive(h, first) and near(h, first)),
                            "hexes": sum(1 for e in m.o.get("effects") or [] if e[2] == "h" and e[5] == tgt and e[0] is not None and e[0] <= first * 10 and (e[1] is None or e[1] >= first * 10)),
                            "from_group": round(_d(pos, cen)) if pos and cen and tgt not in mg else 0}
            # the sum (R-734): each part a measured amount, from the spike's first hit to its outcome; and beside each missed chance what it would have stopped or added
            led = ledger(E, tgt, t, end, bool(died and end < t + ATT_AFTER_S), first)
            for x in missed:
                _amounts(E, x, (tgt, first, bool(died and end < t + ATT_AFTER_S), led))
                if x["kind"] == "strip" and led.get("stopped") is not None:
                    up = {k.replace(" PvP", "") for k in prots_up}
                    x["amount"] = sum(b[2] for b in led["stopped"]["by"] if b[1] and b[1].replace(" PvP", "") in up)
            out.append({"t": round(first, 1), "tm": tm, "team": m.tag[tm], "target": m.roles[tgt], "id": tgt, "kind": "spike", "hurt": None if hurt is None else round(hurt),
                        "pact": None if pk is None else m.roles[pk[0]], "state": target_state, "target_class": "healer" if tgt in E.healer else "other",
                        "dmg": round(dmg), "killed": bool(died and end < t + ATT_AFTER_S), "s": round(end - first, 1), "attackers": [m.roles[a] for a in att],
                        "spread": ld["spread_s"], "in_1s": ld["in_1s"],
                        "strip": {"n": len(strips), "lead": round(min(r["t"] for r in strips) - first, 1) if strips else None, "prot_off": any(r.get("prot") for r in strips),
                                  "at": sorted([round(r["t"] - first, 1), bool(r.get("prot"))] for r in strips),
                                  "rows": srows},          # R-835: each strip as [s against the first big hit, the enchantment it took, the strip, a prot, a heal, a strip that deals damage]
                        "pressure": {"interrupts": len(pr_i), "knockdowns": len(pr_k), "dazed": len(pr_d),
                                     "lead": round(min(pr_i + pr_k) - first, 1) if pr_i or pr_k else None,
                                     "interrupts_at": sorted(round(x - first, 1) for x in pr_i), "knockdowns_at": sorted(round(x - first, 1) for x in pr_k)},
                        "prots_up": prots_up, "prots_cast": [[F.sname(c[1]), round(c[2] - first, 1), outcome(c, end if died and end < t + ATT_AFTER_S else None)] for c in prot_cast],
                        "heals_cast": [[F.sname(c[1]), round(c[2] - first, 1), outcome(c, end if died and end < t + ATT_AFTER_S else None)] for c in heal_cast],
                        "prots_by": [F.name(c[0]) for c in prot_cast], "heals_by": [F.name(c[0]) for c in heal_cast],      # who began each, in the order of prots_cast and heals_cast (a death's "Attempted, failed")
                        "missed": missed, "ledger": led, "spike_casts": dict(went),
                        # the match report's readings (R-810): the set he held at the first big hit, Shadow Shroud on him, what stopped his monks at the spike itself, what landed for him
                        "good": monks_stopped(E, mine, prot_cast + heal_cast, first),      # R-836: his monks' prots and heals for him that the attack stopped
                        "set": target_set(E, tgt, first), "shroud": shroud_on(E, tgt, first, min(end, first + CHANCE_S)), "shroud_by": shroud_by(E, tgt, first, min(end, first + CHANCE_S)), "monks": monks_at(E, monks, tgt, first, end),
                        "landed": landed_casts(E, prot_cast + heal_cast, tgt, first, end, bool(died and end < t + ATT_AFTER_S)),
                        "setups": attempt_setups(E, tm, tgt, first, end)})      # round 8, job A, step 1: each setup the spike wanted and whether it was up (R-911, R-918); read by nothing
    return sorted(out, key=lambda r: r["t"])


def _of_health(dmg, hurt):
    """A burst on a hurt player beside the health he had as it began, with no word on which is the greater: "more than the 186 health he had" read as the
    burst alone killing him where 131 was healed inside it and Deep Wound and degen did the rest (the readability test of 2026-11-29, night: Men v Crew 2:04,
    27:20). The Sum on the next line says what else landed and what he got back."""
    return f"against the {hurt} health he had as it began"


def say_attempt(r, trig=None):
    """A kill attempt in sentences (R-329): what landed together, and every missed chance of both sides, none ranked (R-713)."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    foe = "their" if r["tm"] else ""
    L = [f"{clk(r['t'])} {r['team']} spike on the {r['target']} ({', '.join(r['attackers'])}): {r['dmg']} in 3 s"
         + (f", {_of_health(r['dmg'], r['hurt'])} (a spike by R-780), " if r.get("hurt") else ", ")
         + ("killed him" if r["killed"] else "he lived") + f" (read over {r['s']} s)."]
    if r.get("pact"): L.append(f"He died as the {r['pact']}, whom he had resurrected with Death Pact Signet, died: a pact kill (R-783), not this spike's.")
    L.append(f"Big hits landed over {r['spread']} s ({100 * r['in_1s']:.0f}% of the damage in the first second).")
    st = r["strip"]
    L.append("No strip on him." if not st["n"] else f"{st['n']} strip(s) on him, the first {abs(st['lead'])} s {'before' if st['lead'] < 0 else 'after'} the first big hit"
             + (", a prot taken off." if st["prot_off"] else "."))
    p_ = r["pressure"]
    L.append("No pressure on his monks." if not (p_["interrupts"] or p_["knockdowns"] or p_["dazed"]) else
             f"Pressure on his monks: {p_['interrupts']} interrupt(s), {p_['knockdowns']} knockdown(s), {p_['dazed']} Dazed at the first hit"
             + (f", the first {abs(p_['lead'])} s {'before' if p_['lead'] < 0 else 'after'} it." if p_["lead"] is not None else "."))
    z = r.get("state") or {}
    if z: L.append(f"He stood at {z['health_pct']}% health, his maximum {100 * z['ceiling']:.0f}% of normal, {z['healers_in_range']} healer(s) of his in range, "
                   f"{z['hexes']} hex(es) on him" + (f", {z['from_group']} from his main group." if z["from_group"] else ", with his main group."))
    if r["prots_up"]: L.append(f"Prots on him at the first hit: {', '.join(r['prots_up'])}.")
    if r["prots_cast"] or r["heals_cast"]:
        L.append("Cast on him: " + "; ".join(f"{n} {abs(d)} s {'before' if d < 0 else 'after'} ({o})" for n, d, o in r["prots_cast"] + r["heals_cast"]) + ".")
    if r.get("ledger"): L.append(say_ledger(r["ledger"]))
    L.append(say_parts(r, trig))
    ch = [x for x in r["missed"] if x.get("chance")]
    for x in ch:
        if x["kind"] == "deep wound": continue             # said with the parts (`say_parts`)
        who = x["by"] if isinstance(x["by"], str) else "; ".join(x["by"])
        if x["kind"] == "interrupt" and r.get("hurt") is not None: continue      # R-805: no interrupt is asked on a burst on a hurt player
        if x["kind"] == "interrupt" and x.get("tried"):
            L.append(f"Missed by the defence: {x['skill']} went off; an interrupt was thrown at it and missed ({who}; gvg.report's read: {', '.join(str(r) for r in x['tried'])}).")
        elif x["kind"] == "interrupt": L.append(f"Missed by the defence: {x['skill']} went off with an interrupt ready ({who}){say_amounts(x)}.")
        elif x["kind"] in ("prot", "heal"): L.append(f"Missed by the defence: {who} had {', '.join(x['skills'])} ready, not cast on him{say_amounts(x)}.")
        elif x["kind"] == "strip": L.append(f"Missed by the attack: prot(s) up ({', '.join(x['prots'])}) and a strip ready ({who}), none came{say_amounts(x)}.")
        elif x["kind"] == "pressure": L.append(f"Missed by the attack: an interrupt ready on his monks ({who}), none landed.")
        elif x["kind"] == "let through" and r.get("hurt") is not None: continue      # R-850: asked on a spike only, as the defence's interrupt is
        elif x["kind"] == "let through" and x.get("tried"):
            L.append(f"Missed by the attack: the {x['monk']}'s {x['skill']} landed for him; an interrupt was thrown at it and missed ({who}; gvg.report's read: {', '.join(str(v) for v in x['tried'])}).")
        elif x["kind"] == "let through": L.append(f"Missed by the attack: the {x['monk']}'s {x['skill']} landed for him with an interrupt ready ({who}).")
    for x in r["missed"]:
        if x["kind"] == "deep wound": continue
        if x.get("busy_on"): L.append(f"Not a chance: {x['by']} was busy on {x['busy_on']} (R-711).")
        elif x.get("out_of_energy"): L.append(f"Not a chance: {x['by']} was out of energy (R-681).")
        elif x.get("spiked"): L.append(f"Not a chance: {x['by']} was himself under a spike (R-747).")
        elif x.get("pressed"): L.append(f"Not a chance: {x['by']} was himself under pressure (R-790).")
        elif x.get("barred"): L.append(f"Not a chance: {x['by']}'s {', '.join(x['skills'])} could not be cast ({', '.join(x['barred'])}).")
        elif x.get("disabled"): L.append(f"Not a chance: {x['by']}'s {', '.join(x['skills'])} disabled by {', '.join(x['disabled'])}.")
    return " ".join(x for x in L if x)


# ------------------------------------------------------------------ the ledger (the catalogue's stage 4; R-734: "a death is a sum")
RECAP_NEAR_S = (1, 4)       # gvg.report's recap of a survived spike is this attempt's where its second lies from this long before our first big hit to this long after
                            # our reading of it ends (on the development set its second is a median 2.7 s after our first big hit, 0.5 to 5 s for all but three of 131)


def _recap(E, tgt, t0, t1, died, first=None):
    """gvg.report's recap of this attempt, or None: of his death (within 2 s of it, as the death account reads it), or of the survived spike nearest our first
    big hit. Its figures are its own estimates, shown beside ours (R-717), checked against the replays (R-707: ENGINE_NOTES section 44)."""
    if died: R = [r for r in E.recaps if r["who"] == tgt and r.get("kind") == "death" and abs(r["t"] / 10 - t1) <= 2]
    else: R = [r for r in E.recaps if r["who"] == tgt and r.get("kind") == "save" and (first if first is not None else t0) - RECAP_NEAR_S[0] <= r["t"] / 10 <= t1 + RECAP_NEAR_S[1]]
    return min(R, key=lambda r: abs(r["t"] / 10 - (t1 if died else first if first is not None else t0)), default=None)


def ledger(E, tgt, t0, t1, died, first=None):
    """The sum of a kill attempt on tgt, each part a measured amount (R-734; docs/EXECUTION.md "The logical core"):

        health at the start + healing  against  what landed (hits by their players, hits by their NPCs, degen, Deep Wound)  ->  health at the end

    read between two of his samples, the last at or before t0 and the first at or after t1 (his death, where he died), so that the two ends are health the
    replay itself recorded. `unread` is what the parts leave over (start + healed + deep_wound_back - landed - end): regen, life stolen or given, a weapon
    set changed, the second between two samples; it is kept and shown, never spread over the parts (R-460). What never landed is not in the replays: damage
    stopped by prots and attacks blocked are gvg.report's, from its recap of the death or the survived spike where it has one (`stopped`; None where it has
    none: not known, never nought). `off_shield`: of the hits, what landed while he held a set with no shield and was not casting, and what a shield would
    have stopped of it (`Forensics.sets_damage`; None where he carries no shield set). Health is in points (`Forensics.health`)."""
    F, m = E.F, E.m
    ts = F._track(tgt)[0]
    # The start is his last sample before t0, never the one at t0's own tenth: what lands is counted after the start sample (`taken`), so a first hit recorded at
    # the very tenth of a sample was left out of the sum while his health there was that of before it (Men v Crew 2:04, Men's Ranger: 84 health and 149 landed
    # in a sum whose head says 212 landed on the 186 he had; "66 less than the parts give" was the first hit). It is also the health the burst on a hurt player
    # is read from (`Forensics.spikes`: "the health the replay last found him at before its first hit"), so the head and the sum now give one figure.
    i0 = F.sample(tgt, t0 - .05)
    if i0 is None or not F.health(tgt, ts[i0]): i0 = F.sample(tgt, t0)       # no sample before it that finds him alive with his health read (he had just been brought back): the one at t0, as before
    s0 = ts[i0] if i0 is not None else t0
    i1 = None if died else F.sample(tgt, t1, after=True)
    s1 = t1 if died or i1 is None else ts[i1]
    start, mx = F.health(tgt, s0), F.max_health(tgt, s0)
    end = 0.0 if died else (F.health(tgt, s1) if i1 is not None else None)
    tk, rows = F.taken(tgt, s0, s1)
    ev = [(u, 0, n) for u, n, k, _src in rows if k != "degen"]                 # (second, 0 damage or 1 healing, amount): what lands before what heals inside one tenth
    dg = m.degen().cut(tgt, s0, s1)                                            # every source: the enemy's, nobody's, the hall's
    degen = sum(r[1] for r in dg)
    ev += [(float(r[0]), 0, r[1]) for r in dg]
    F.deep_wound_at(tgt, s0)
    dw = 0.0
    dw_back = 0.0
    for a_, b_ in F._dw.get(tgt, ()):                                          # Deep Wound as it lands takes its cut of his health with his maximum, and gives it back as it ends
        v = F.max_health(tgt, a_ - .6)
        cut = min(DEEP_WOUND_MAX, DEEP_WOUND_SHARE * v) if v else float(DEEP_WOUND_MAX)
        if s0 < a_ <= s1: dw += cut; ev.append((a_, 0, cut))
        if s0 < b_ <= s1 and not (died and b_ >= s1 - .2): dw_back += cut; ev.append((b_ + .05, 2, cut))
    ev += [(u, 1, n) for u, _h, n in E.hl.get(tgt, ()) if s0 < u <= s1]
    ev.sort()
    # Healing is recorded as cast, whether or not he had the health missing to take it: what landed is read by walking the parts in order from his health at
    # the start, a heal filling him no further than his maximum at that second; the rest of it is overhealing, kept apart
    h, healed, over, by_monk = start, 0.0, 0.0, 0.0
    raw = sum(n for _, k, n in ev if k == 1)
    if start is not None:
        for u, k, n in ev:
            if not k: h = max(0.0, h - n); continue
            cap = F.max_health(tgt, u) or mx
            got = max(0.0, min(n, cap - h))
            h += got
            if k == 1: healed += got; over += n - got
    landed = tk["hit"] + tk["npc"] + degen + dw
    out = {"from": round(s0, 1), "to": round(s1, 1), "max": None if mx is None else round(mx), "start": None if start is None else round(start),
           "hits": round(tk["hit"]), "npc": round(tk["npc"]), "degen": round(degen), "deep_wound": round(dw), "landed": round(landed),
           "healed": round(healed) if start is not None else None, "overhealed": round(over) if start is not None else None, "heals_cast": round(raw),
           "deep_wound_back": round(dw_back), "end": None if end is None else round(end)}
    out["unread"] = None if start is None or end is None else round(end - h)   # his health at the end less what the parts give: more is healing or regen unseen, less is damage unseen
    rc = _recap(E, tgt, t0, t1, died, first)
    if rc is None: out["stopped"] = None
    else:
        pv = [[F.name(p[0]) if p[0] in m.PL else None, F.sname(p[1]) if p[1] is not None else None, round(p[4] or 0), p[3] or 0] for p in rc.get("prev") or []]
        out["stopped"] = {"amount": round(sum(p[2] for p in pv)), "blocked": sum(p[3] for p in pv), "by": pv, "recap_t": round(rc["t"] / 10, 1),
                          "their_damage": round((rc.get("totals") or {}).get("damage_taken_estimate") or 0), "their_healing": round((rc.get("totals") or {}).get("healing_received_estimate") or 0)}
    sd = F.sets_damage(m.team(tgt), s0, s1, who=[tgt])["players"].get(F.name(tgt))
    out["off_shield"] = {"landed": sd["off_shield_not_casting"], "shield_would_stop": sd["shield_would_stop"]} if sd and sd["has_shield_set"] else None
    return out


def say_ledger(g, who="He"):
    """The sum in a sentence: what he had, what landed by kind, what was stopped and healed, what he was left with."""
    if not g or g.get("start") is None: return "His health is not in the replay here, so the sum cannot be set out."
    if not g["landed"] and g.get("end") == 0 and g.get("stopped") is None:      # R-460: said, never a blank
        return (f"The sum cannot be set out: {who.lower()} had {g['start']} health of {g['max']} and nothing landed on him in the replay's record, and gvg.report has no recap of the death "
                "(not seen by the observer, life stolen, his own sacrifice): the record does not say what killed him.")
    parts = [f"{g['hits']} in hits"] + [f"{g[k]} {w}" for k, w in (("npc", "from their NPCs"), ("degen", "in degen"), ("deep_wound", "from Deep Wound")) if g[k]]
    st = g.get("stopped")
    L = [f"The sum: {who} had {g['start']} health of {g['max']}; {g['landed']} landed ({', '.join(parts)}); "
         + ("what was stopped before it landed is not in gvg.report's record of this attempt; " if st is None else
            f"{st['amount']} stopped before it landed" + (" (" + ", ".join(f"{b[1] or 'unnamed'} {b[2]}" for b in st["by"][:4] if b[2]) + ")" if any(b[2] for b in st["by"]) else "")
            + (f", {st['blocked']} attack{'s' if st['blocked'] != 1 else ''} blocked" if st["blocked"] else "") + " by gvg.report's estimate; ")
         + f"{g['healed']} healed" + (f" ({g['overhealed']} more cast on him was overhealing)" if g.get("overhealed") else "")
         + (f", {g['deep_wound_back']} back as Deep Wound came off" if g.get("deep_wound_back") else "")
         + (f"; he ended at {g['end']}" if g.get("end") is not None else "; his health at the end is not in the replay")
         + (f" ({abs(g['unread'])} {'more' if g['unread'] > 0 else 'less'} than the parts give)." if g.get("unread") not in (None, 0) else ".")]
    o = g.get("off_shield")
    if o and o["shield_would_stop"]: L.append(f"{o['landed']} of the hits landed while he held a set with no shield and was not casting: a shield would have stopped about {o['shield_would_stop']}.")
    return " ".join(L)


WOULD_BALANCE = 60          # "would he have lived" is told only where the parts of the sum explain the death to within this (the sum balances within 60 on 88% of spikes)
ENCH_LONGER = 1.2           # a weapon set that lengthens enchantments adds a fifth (the sets' `ench`, gvg.report's)
DIVINE_FAVOR = 3.2          # a Monk spell cast on an ally heals him this much for each rank of its caster's Divine Favor
_USUAL = {}


def usual_rank(name, attr):
    """The middle rank among the players who carry this skill in the matches that count and whose rank in its attribute gvg.report has: read where it has
    none for this caster (a third of the monks have no Protection Prayers rank; R-785: a limit he accepted), and said as such. None where nobody's is known.
    The matches that count are `common.replay_ids()` (R-906: taken in by a Train batch, from the line on, no henchman game), so it moves only when a
    batch is added; it was every match listed from September on, and "Update matches" moved three prots by one with no training (R-901)."""
    if not _USUAL:
        import glob, json, os, statistics
        from common import REPO, TRAIN_FROM, replay_ids, skill_row
        by = collections.defaultdict(list); count = set(replay_ids())
        for f in sorted(glob.glob(os.path.join(REPO, "data", "matches", "20*.json"))):
            if os.path.basename(f)[:7] < TRAIN_FROM[:7]: continue
            d = json.load(open(f, encoding="utf-8"))
            for mt in (d["matches"] if isinstance(d, dict) else d):
                if mt.get("id") not in count: continue
                for p_ in mt.get("players") or []:
                    at = p_.get("attrs") or {}
                    for sid in p_.get("bar") or []:
                        r = skill_row(sid) if sid else None
                        if r and r.get("attr") in at: by[((r.get("name") or "").replace(" (PvP)", ""), r["attr"])].append(at[r["attr"]])
        _USUAL.update({k: int(statistics.median_low(v)) for k, v in by.items()})
        _USUAL[None] = None
    return _USUAL.get((name, attr))


def prot_would(E, h, skill, tgt, cast_at, died, led, dw_off=False):
    """R-784, R-785, R-791: what the prot `skill`, begun by monk h on tgt at cast_at (the moment of his missed chance), would have stopped and healed of
    what then landed on tgt, by the skill's own rule (`forensics.PROT_RULES`) at h's rank in its attribute (gvg.report's; the usual rank of those who
    carry the skill where it has none: `usual`), from the second it would have landed to the end of the attempt's sum or of the skill. The sum is walked
    again, event by event as `ledger` lays it out (hits, degen, Deep Wound, the heals that landed), once as it was and once with the prot on him:
        stopped   what the prot takes off the hits (a block: its chance times what an attack of that attacker did on average this match, R-791)
        healed    what the prot heals of itself and adds to the heals that landed, as far as he had the health missing to take it; with a Monk spell
                  its caster's Divine Favor on the cast
        lives     where he died: would he have been above nought at every moment to the end, on what landed? None where the parts of the sum do not
                  explain the death (WOULD_BALANCE): not told, never guessed (R-460). `left`: the lowest it leaves him (below nought: how far short)
    An upper bound (R-785): attackers change target when they see a prot, and what would have landed on him after the second he died is in no
    record. None where the skill has no rule; `unread` where his health is not in the replay there, or (`rank` None) no rank is known for the skill:
    said, never a nought (R-460).
    dw_off (R-823 as he amended it, 2026-11-29: a removal is read with "the heal/prot/divine favour that would have come with the particular removal
    skill"): the prot is one that also takes conditions off (Life Sheath), read for Deep Wound left on him: as it lands his health and his maximum rise
    by what Deep Wound took (`gives`; nought where it would have landed before the Deep Wound did), and its caster's Divine Favor counts whether or not
    the prot itself heals (it comes with the cast)."""
    from forensics import prot_rule, _act
    import movepower
    F, m = E.F, E.m
    sid = next((x for x in (m.A[h].get("bar") or []) if x and F.sname(x) == skill), None)
    sd = F.sdata(sid) if sid is not None else {}
    rule = prot_rule(sd)
    if rule is None: return None
    if not led or led.get("start") is None: return {"rule": True, "unread": True}
    name, ty = tname(F, sid), sd.get("type") or ""
    mine = movepower._ranks().get((E.rid, m.nm(h))) or {}
    rank, usual = mine.get(sd.get("attr")), False
    if rank is None: rank, usual = usual_rank(name, sd.get("attr")), True
    if rank is None: return {"rule": True, "unread": True, "rank": None}
    def val(k):
        if isinstance(k, (int, float)): return float(k)
        v = next((p_["values"] for p_ in sd.get("prog") or [] if p_.get("name") == k), None)
        if v is None: raise KeyError(f"prot_would: {name} has no figure named {k!r} in the skill data")       # R-460
        return float(v[min(int(rank), len(v) - 1)])
    land = cast_at + cast_s(sd) * (2 if "Spell" in ty and F.dazed_at(h, cast_at) else 1)
    dur = val(rule["dur"])
    i_ = F.sample(h, cast_at)
    w_ = F._track(h)[3][i_] if i_ is not None else -1
    if "Enchantment" in ty and w_ is not None and 0 <= w_ < len(F.sets.get(h) or ()) and F.sets[h][w_].get("ench"): dur *= ENCH_LONGER
    s0, s1 = led["from"], led["to"]
    off = land + dur
    if rule.get("ends_on_attack"): off = min(off, next((u for u in E.att.get(tgt, ()) if u > land), off))
    fx = _fx(E)
    # an enchantment does not stack with itself: while the same skill is already on him (a team mate's cast of it, by the effects record) this cast adds
    # nothing (it matters since R-828: a monk is read for his own chance beside a team mate's prot that landed)
    same = [(x[0], x[1]) for x in fx.get(tgt, ()) if x[2] == name and x[0] < s1 and x[1] > land]
    hexed = any(x[4] == "h" and x[0] <= land <= x[1] for x in fx.get(tgt, ()))
    if rule.get("needs") == "hex" and not hexed: off = land - 1
    if rule.get("needs") == "hex or condition" and not hexed and not any(e[2] == "c" and e[5] == tgt and e[0] is not None and e[0] <= land * 10 and (e[1] is None or e[1] >= land * 10) for e in m.o.get("effects") or ()): off = land - 1
    # the events of the sum, as `ledger` lays them out: (second, order, kind, amount, the hit)
    ev = [(x[0], 0, "hit", x[1], x) for x in F.hits_on(tgt) if s0 < x[0] <= s1]
    ev += [(float(r[0]), 0, "degen", r[1], None) for r in m.degen().cut(tgt, s0, s1)]
    F.deep_wound_at(tgt, s0)
    for a_, b_ in F._dw.get(tgt, ()):
        v = F.max_health(tgt, a_ - .6)
        c_ = min(DEEP_WOUND_MAX, DEEP_WOUND_SHARE * v) if v else float(DEEP_WOUND_MAX)
        if s0 < a_ <= s1: ev.append((a_, 0, "dw", c_, None))
        if s0 < b_ <= s1 and not (died and b_ >= s1 - .2): ev.append((b_ + .05, 2, "back", c_, None))
    ev += [(u, 1, "heal", n, None) for u, _h, n in E.hl.get(tgt, ()) if s0 < u <= s1]
    gives, dw_end = 0.0, None                              # dw_off: the Deep Wound on him as the prot lands comes off with it
    if dw_off:
        on_ = next(((a_, b_) for a_, b_ in F._dw.get(tgt, ()) if a_ <= land <= b_ + .05), None)
        if on_ is not None:
            v = F.max_health(tgt, on_[0] - .6)
            gives, dw_end = (min(DEEP_WOUND_MAX, DEEP_WOUND_SHARE * v) if v else float(DEEP_WOUND_MAX)), on_[1]
    add = []                                               # what the prot heals of itself, as events of their own
    df = []                                                # R-812 (amending R-798): Divine Favor's heal counts only where the prot itself heals him (Spirit Bond, Shielding Hands), never on its own (Guardian, Shield Guardian)
    if "Spell" in ty and (sd.get("prof") or "") == "Monk" and (h == tgt or not rule.get("party")) and mine.get("Divine Favor") and land <= s1: df.append((land, 1, "prot", DIVINE_FAVOR * mine["Divine Favor"], None))      # on himself too (R-796): a Monk spell heals its target, an untargeted one its caster
    if rule.get("regen"):
        u = land + 1
        while u <= min(off, s1) + 1e-6: add.append((u, 1, "prot", 2 * val(rule["regen"]), None)); u += 1
    if rule.get("end_heal") and land <= off <= s1: add.append((off, 1, "prot", val(rule["end_heal"]), None))
    mx = led.get("max")
    kind = rule["kind"]
    n_hex = sum(1 for x in fx.get(tgt, ()) if x[4] == "h" and x[0] <= land <= x[1] and (F.sdata(x[6]).get("prof") or "") == "Necromancer") if rule.get("per_hex") else 0
    def walk(on):
        st = {"k": 0, "used": False, "blind": {}}
        hp, lo, early, stopped, healed, more = float(led["start"]), None, False, 0.0, 0.0, 0.0
        for u, _o, k, n, x in sorted(ev + (add + ([(land, 1, "off", gives, None)] if gives and land <= s1 else []) if on else []), key=lambda r: (r[0], r[1])):
            cap = (F.max_health(tgt, u) or mx or hp) + more
            up = on and land - 1e-6 <= u <= off + 1e-6 and not any(a_ <= u <= b_ for a_, b_ in same)
            if k == "off": more += n; hp += n              # Deep Wound taken off: his health and his maximum rise by what it took
            elif k == "back" and on and gives and dw_end is not None and abs(u - .05 - dw_end) < 1e-6: pass      # ... and it gives nothing back a second time as its own end comes
            elif k in ("heal", "back", "prot"):
                got = max(0.0, min(n, cap - hp)); hp += got
                if k == "prot": healed += got
                elif k == "heal" and up and kind == "share" and rule.get("more"):
                    g2 = max(0.0, min(n * val(rule["more"]) / 100, cap - hp)); hp += g2; healed += g2
            else:
                s_ = h_ = 0.0
                if up and k == "hit":
                    _t, _n, src, cls, direct, cast_t, resp, crit = x
                    if kind == "block":
                        if cls == "attack" and not (rule.get("first") and st["used"]) and (rule.get("only") != "enchanted" or any(y[4] == "e" and y[0] <= u <= y[1] for y in fx.get(src, ()))):
                            p_ = rule["p"] * ((1 - rule["p"]) ** st["k"] if rule.get("first") else 1)
                            s_ = min(n, p_ * (F.attack_avg(src) or n))
                            if rule.get("first") and rule.get("heal"): h_ = p_ * val(rule["heal"])
                            st["k"] += 1
                        if rule.get("armor") and resp: s_ += resp * (1 - s_ / n) * (1 - 2 ** (-val(rule["armor"]) / 40))
                    elif kind == "full":
                        if (cls == "attack" and rule.get("attacks")) or (cls == "spell" and direct and cast_t is not None and cast_t >= land - 1e-6 and rule.get("spells")): s_ = n      # a spell already cast on him as the prot lands is not stopped
                    elif kind in ("next", "each"):
                        if not st["used"]:
                            s_ = min(n, val(rule["cap"])); h_ = s_ if rule.get("heal") else 0.0
                            st["used"] = kind == "next"
                    elif kind == "fatal":
                        if not st["used"] and hp - n <= 0: s_, h_, st["used"] = n, (val(rule["heal"]) if rule.get("heal") else 0.0), True
                    elif kind == "share": s_ = n * val(rule["less"]) / 100
                    elif kind == "cap": s_ = max(0.0, n - rule["share"] * cap)
                    elif kind == "ramp": st["k"] += 1; s_ = min(n, rule["step"] * st["k"])
                    elif kind == "armor":
                        if resp:
                            arm = rule["per_hex"] * n_hex if rule.get("per_hex") else val(rule["armor"])
                            s_ = resp - (resp / 1.41 if rule.get("no_crit") and crit else resp) * 2 ** (-arm / 40)
                    elif kind == "flat": s_ = min(n, val(rule["cut"]))
                    elif kind == "bond":
                        if cls in ("attack", "spell", "skill") and st["k"] < rule["hits"]:
                            st["k"] += 1
                            if n > rule["over"]: h_ = val(rule["heal"])
                    elif kind == "onhit":
                        if not st["used"]: h_, st["used"] = val(rule["heal"]), True
                    elif kind == "blind":
                        if cls == "attack":
                            if st["blind"].get(src, -1) >= u: s_ = rule["miss"] * n
                            st["blind"][src] = u + rule["blind_s"]
                hp -= n - s_; stopped += s_
                if h_:
                    got = max(0.0, min(h_, cap - hp)); hp += got; healed += got
            if hp <= 0 and u < s1 - .3: early = True
            if u >= land - 1e-6: lo = hp if lo is None else min(lo, hp)
        return hp, lo, early, stopped, healed
    hp1, lo1, _e1, stopped, healed = walk(True)
    if df and (healed > 0 or dw_off):
        add += df
        hp1, lo1, _e1, stopped, healed = walk(True)
    out = {"rule": True, "stopped": round(stopped), "healed": round(healed), "rank": int(rank), **({"usual": True} if usual else {}), **({"gives": round(gives)} if dw_off else {})}
    if died:
        hp0, _lo0, early0, _s0, _h0 = walk(False)
        if early0 or hp0 > WOULD_BALANCE: out["lives"] = None
        else:
            left = min(lo1 if lo1 is not None else hp1, hp1 - max(hp0, 0.0))
            out["lives"], out["left"] = bool(left > 0), round(left)
    return out


def _amounts(E, row, ctx=None):
    """R-734: beside a missed chance, what it would have stopped or added, measured and not ranked. On a heal: what a cast of that skill gave that player
    on average this match (`Exec.per_use`: its healing and prevention a cast). On a prot (R-784: gvg.report credits prots with little, so that figure
    read 20 to 60): what the skill's own rule would have stopped and healed of what landed on him, and where he died whether he would have lived
    (`prot_would`; ctx = (the target, the second the chance is read from, did he die, the attempt's sum); the old figure is kept as `gave`). On an
    interrupt: the damage a cast of the skill that went off did for its caster. Added to the row as `amounts`; a skill gvg.report cannot measure
    (R-704 c), one he never cast this match, or a prot with no rule is None, never nought."""
    if row["kind"] in ("prot", "heal") and row.get("id") is not None:
        out = {}
        for nm in row.get("skills") or ():
            u = E.per_use(row["id"], nm)
            gave = None if u is None or u.get("unmeasured") or "healing" not in u else {"healed": u["healing"], "stopped": u["stopped"], "casts": u["casts"]}
            if row["kind"] == "prot":
                w = prot_would(E, row["id"], nm, ctx[0], ctx[1] + row["at"], ctx[2], ctx[3]) if ctx is not None and row.get("chance") and row.get("at") is not None else None
                out[nm] = None if w is None else dict(w, gave=gave)
            else: out[nm] = gave
        row["amounts"] = out
    elif row["kind"] == "interrupt" and row.get("caster") is not None:
        u = E.per_use(row["caster"], row["skill"])
        row["amount"] = None if u is None or "damage" not in u else {"damage": u["damage"], "casts": u["casts"]}
    return row


def say_amounts(x):
    """The amount beside a missed chance, in words (R-734)."""
    nm = lambda s_: s_.replace(" PvP", "")
    if x["kind"] == "prot" and any((v or {}).get("rule") for v in (x.get("amounts") or {}).values()):
        P = []
        for k in x.get("skills") or ():
            v = (x.get("amounts") or {}).get(k)
            if v is None: P.append(f"{nm(k)}: no rule for it, not read")
            elif v.get("unread"): P.append(f"{nm(k)}: not read, " + ("no rank is known for it" if "rank" in v else "his health is not in the replay here"))
            else:
                w = f"{nm(k)} about {v['stopped']} stopped" + (f" and {v['healed']} healed" if v["healed"] else "")
                if v.get("usual"): w += f" (at the usual rank, {v['rank']}: his is not in gvg.report's record)"
                if "lives" in v:
                    w += (": the replay's record of this death does not hold all his health or all the damage, so whether he would have lived is not told" if v["lives"] is None
                          else f": enough to outlast what landed before he died, about {v['left']} health left" if v["lives"] else f": not enough to outlast what landed, {abs(v['left'])} short")
                P.append(w)
        return ("; what each would have stopped and healed of what landed, by the skill's own rule (R-784, an upper bound): " + "; ".join(P)) if P else ""
    if x["kind"] in ("prot", "heal"):
        A = x.get("amounts") or {}
        P = []
        for k in x.get("skills") or ():
            v = A.get(k)
            if v is None: P.append(f"{nm(k)}: not measured by gvg.report")
            else: P.append(f"{nm(k)} about " + " and ".join(p_ for p_ in ((f"{v['stopped']} stopped" if v["stopped"] else ""), (f"{v['healed']} healed" if v["healed"] or not v["stopped"] else "")) if p_) + " a cast")
        return ("; what a cast gave him on average this match: " + ", ".join(P)) if P else ""
    if x["kind"] == "interrupt":
        v = x.get("amount")
        return f" (about {v['damage']} damage a cast for its caster this match)" if v else ""
    if x["kind"] == "strip":
        v = x.get("amount")
        return f"; the prots on him stopped {v} in this attempt by gvg.report's estimate" if v is not None else ""
    return ""


# ------------------------------------------------------------------ the readings the match report asks for (R-804, R-810; built on the attempt and the death)
SAVE_STEP_S = 0.1           # the latest start that still saves him is looked for on this grid, from the monk's chance to the death


def target_set(E, tgt, t):
    """The weapon set the target held at t (the replay's own record of his set): its label, whether it has a shield, and whether he carries a set with
    one at all (`has_shield`: where he carries none, holding no shield is no choice of his). None where the replay does not say."""
    w = E.F.weapon_set(tgt, t)
    if w is None: return None
    return {"label": w["label"], "shield": "Shield" in w["label"], "has_shield": any("Shield" in s_["label"] for s_ in E.F.sets.get(tgt, []))}


AEGIS_MAX_S = 3.6           # an effect that bars hostile spells is read no longer than this from its start: Aegis (PvP) lasts 1 to 3 s, a fifth longer on an
                            # enchanting set, and the record's end for it is gvg.report's own simulation (4 s on 125 of 163, 6 s on 14: checked 2026-11-28, R-707)
THROWN_GAP_S = 6            # two spikes thrown at one player are this far apart, as two spikes landed are (`events._spikes`)
THROWN_DMG = 300            # a spike thrown is usual damage of this much or more inside SPIKE_S (his word, 2026-11-29, on R-837's 400: "Let's set it at 300."); a
                            # kill attempt stays a spike of SPIKE_DMG landed, so more of the spikes thrown now land too little to be one. Read at its
                            # heaviest SPIKE_S (`thrown`), so that the lower line does not make a spike's lead-in its start


def thrown(E, atts):
    """R-837, the spike thrown: every time one team aimed at one player skills and attacks whose usual damage adds to THROWN_DMG or more inside SPIKE_S,
    whatever landed, read at its heaviest SPIKE_S (the heaviest taken first, no two at one player inside THROWN_GAP_S). A kill attempt (`attempts`) is told by what landed, so a spike that Aegis, a block or a prot stops outright is no attempt and no
    reading of the attempts can see it (found 2026-11-28: 41 attempts with Aegis up against 7,065 casts of it). What is aimed: the other team's players'
    casts on him of skills that did damage for them this match, each at what a cast of it did for its caster on average (`Exec.per_use`, gvg.report's
    summary; a skill that hits several players is priced at all it hit: the limit), read at the cast's end whether it finished, was stopped or was
    interrupted; and their attacks begun on him, each at that attacker's average attack (`Forensics.attack_avg`). Checked against the raw record (R-707,
    16 matches, 303 Aegis): of the spells and hexes aimed at a player that end while Aegis is on him 46 of 56 stop with no interrupt recorded, against
    13 of 320 in the 3 s either side of it: a spell on a player who cannot be its target is a cast that stops.
    A row: `usual` (the damage aimed), `by`, `n`, `spells` and `attacks` (how many of each; a signet or a touch skill with the spells), `failed` (spells
    that stopped with no interrupt), `interrupted`, `landed` (what that team's players did land on him from the first to SPIKE_S after it), `killed`
    (dead inside ATT_AFTER_S, as an attempt reads it) and `died` (when, in s against its first skill), `attempt` (a kill attempt of that team on him inside SPIKE_S of it: the spike did land),
    `aegis` (an effect on him whose text bars hostile spells, overlapping it: [from, to] in s against its first skill, and who cast it), `blocks` (his
    effects that block attacks, up at its start), `health` and `healer` for setting like with like. A record: no play reads it."""
    import re
    F, m = E.F, E.m
    F.casts()
    fx = _fx(E)
    immune = re.compile(r"cannot be the target of (enemy|hostile) spells", re.I)
    block = re.compile(r"block|attacks against .{0,40}fail", re.I)
    deaths, landed = collections.defaultdict(list), collections.defaultdict(list)
    for e in F.ev:
        if e[1] == "dt" and e[0] / 10 < E.M.over: deaths[e[2]].append(e[0] / 10)
        elif e[1] == "dm" and e[2] in m.PL and e[3] in m.PL and (e[5] or 0) > 0: landed[(m.team(e[2]), e[3])].append((e[0] / 10, e[5]))
    out = []
    for tm in (1, 2):
        mine = set(F.players(tm))
        ev = collections.defaultdict(list)                # target -> [(second it lands, usual damage, attack / spell, who, skill, how it ended)]
        for a in mine:
            for c in F._by_agent.get(a, ()):
                if c[5] not in m.PL or m.team(c[5]) == tm or c[3] is None: continue
                u = E.per_use(a, c[1])
                if not u or not u.get("damage"): continue
                ev[c[5]].append((c[3], u["damage"], "attack" if F.is_attack(c[1]) else "spell", a, tname(F, c[1]), c[4]))
        for e in F.ev:
            if e[1] == "at" and e[2] in mine and e[3] in m.PL and m.team(e[3]) != tm:
                av = F.attack_avg(e[2])
                if av: ev[e[3]].append((e[0] / 10, av, "attack", e[2], None, "attack"))
        mine_att = [r for r in atts if r["tm"] == tm]
        for tgt, L in ev.items():
            L.sort(key=lambda x: x[0])
            # a spike thrown is read at its heaviest SPIKE_S: of every skill or attack from which THROWN_DMG or more is aimed at him inside SPIKE_S, the
            # heaviest is taken first, and no other inside THROWN_GAP_S of one taken. (Taken in the order of time, as it was at 400, a spike's lead-in
            # became its start once the line came down to 300: of the 1,196 spikes of the development set 368 began a middle 1.3 s early and lost the
            # skills past their window, 360 of them reading under 400.)
            T_ = [x[0] for x in L]
            wins = [(i, bisect.bisect_right(T_, x[0] + SPIKE_S)) for i, x in enumerate(L)]
            cand = sorted(((sum(y[1] for y in L[i:j]), i, j) for i, j in wins), key=lambda c: (-c[0], c[1]))
            took = []
            for n, i, j in cand:
                if n < THROWN_DMG: break
                if any(abs(L[i][0] - L[k][0]) < THROWN_GAP_S for _n, k, _j in took) or not F.alive(tgt, L[i][0]): continue
                took.append((n, i, j))
            for n, i, j in sorted(took, key=lambda c: c[1]):
                x, win = L[i], L[i:j]
                t = x[0]
                up = [q for q in fx.get(tgt, ()) if q[4] != "h" and q[0] <= t + SPIKE_S and q[1] >= t]
                ae = [(q[0], min(q[1], q[0] + AEGIS_MAX_S)) + tuple(q[2:]) for q in up if immune.search(F.sdata(q[6]).get("desc") or "")]
                ae = [q for q in ae if q[1] >= t]
                hp = (m.snap(tgt, round(t * 10)) or {}).get("hp")
                out.append({"t": round(t, 1), "tm": tm, "team": m.tag[tm], "target": m.roles[tgt], "id": tgt, "usual": round(n), "n": len(win),
                            "by": sorted({m.roles[y[3]] for y in win}), "spells": sum(1 for y in win if y[2] == "spell"), "attacks": sum(1 for y in win if y[2] == "attack"),
                            "failed": [y[4] for y in win if y[2] == "spell" and y[5] == "cancelled"], "interrupted": sum(1 for y in win if y[5] == "interrupted"),
                            "landed": round(sum(v for u_, v in landed.get((tm, tgt), ()) if t - .05 <= u_ <= t + SPIKE_S)),
                            "killed": any(t <= d <= t + ATT_AFTER_S for d in deaths[tgt]),
                            "died": next((round(d - t, 1) for d in deaths[tgt] if t <= d <= t + ATT_AFTER_S), None),      # s against its first skill: Aegis coming during it is set against the targets still alive then
                            "attempt": any(r["id"] == tgt and abs(r["t"] - t) <= SPIKE_S for r in mine_att),
                            "aegis": None if not ae else [round(min(q[0] for q in ae) - t, 1), round(max(q[1] for q in ae) - t, 1), m.roles.get(ae[0][3])],
                            "blocks": sorted({q[2] for q in up if q[0] <= t and block.search(F.sdata(q[6]).get("desc") or "")}),
                            "health": hp, "healer": tgt in E.healer})
    return sorted(out, key=lambda r: r["t"])


def say_thrown(r):
    """A spike thrown, in a sentence (R-837)."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    w = (f"{clk(r['t'])} {r['team']} threw a spike at the {r['target']} ({', '.join(r['by'])}): {r['n']} skills and attacks worth about {r['usual']} inside {SPIKE_S} s "
         f"({r['spells']} spell{'s' if r['spells'] != 1 else ''}, {r['attacks']} attack{'s' if r['attacks'] != 1 else ''}); {r['landed']} landed and he {'died' if r['killed'] else 'lived'}.")
    if r.get("aegis"):
        w += (f" Into Aegis" + (f" from the {r['aegis'][2]}" if r['aegis'][2] else "") + f" ({r['aegis'][0]} s to {r['aegis'][1]} s against the first skill)"
              + (f": {len(r['failed'])} spell{'s' if len(r['failed']) != 1 else ''} could not land ({', '.join(r['failed'])})." if r["failed"] else ": no spell is recorded stopping on it."))
    elif r.get("blocks"): w += f" A block was up on him ({', '.join(r['blocks'])})."
    return w


def ench_off(E):
    """Every enchantment a strip took off a player, by (player, tenth of a second, its name as the strip record spells it): [its skill id] (the replay's
    effects whose end is `enchantment_removed_lifo`). The strip record (`eventlayer`) names the enchantment; this gives its skill data, so a strip can be
    read by what it took (R-835)."""
    if getattr(E, "_off", None) is None:
        E._off = {}
        for e in E.m.o.get("effects") or []:
            if e[2] == "e" and e[6] == "enchantment_removed_lifo" and e[1] is not None: E._off.setdefault((e[5], e[1], E.F.sname(e[3])), [e[3]])
    return E._off


def monks_stopped(E, mine, casts, first, until=CHANCE_S):
    """R-836, the attack's good play on the target's monks: each prot or heal a monk began for the target, by CHANCE_S after the first big hit, that the
    attack stopped: [the player who stopped it and with what (None where the record names none), the monk, his skill, s against the first big hit].
    A knockdown is on the monk's own row (`monks_at`'s `down`, with `down_by`): he need not have been casting (his words). `until`: on a player kept in
    danger, who has no first big hit, the casts are read to the end of it (his death, or his escape)."""
    F, m, out = E.F, E.m, []
    for c in casts:
        if c[4] != "interrupted" or c[2] - first > until: continue
        by = F.stopped_by(c)
        if by is not None and by[0] not in mine: continue
        out.append([m.roles[by[0]] if by else None, (by[1] or "").replace(" PvP", "") if by else None, m.roles[c[0]], tname(F, c[1]), round(c[2] - first, 1)])
    return out


def shroud_on(E, tgt, t0, t1):
    """Shadow Shroud on the target between t0 and t1 (he cannot be the target of enchantments: no enchantment prot can be cast on him, and a prot not
    cast under it is no fault, `Forensics.chances`): [from, to] in seconds from t0, or None."""
    E.F.barred(tgt, "enchant", t0)
    R = [(a, b) for a, b, _n in E.F._bar.get((tgt, "enchant"), ()) if a <= t1 and b >= t0]
    return [round(min(a for a, _ in R) - t0, 1), round(max(b for _, b in R) - t0, 1)] if R else None


def shroud_by(E, tgt, t0, t1):
    """Who put the Shadow Shroud of `shroud_on` on the target (R-849: said as the attack's good play, with the player who did it as the other parts of the
    attack's good play are): the enemy player whose cast of it on him finished nearest the hex's start, inside a second of it; None where the record has no
    such cast."""
    import pressure as PR
    F, m = E.F, E.m
    F.barred(tgt, "enchant", t0); F.casts()
    R = [a for a, b, _n in F._bar.get((tgt, "enchant"), ()) if a <= t1 and b >= t0]
    if not R: return None
    C = [(abs((c[3] if c[3] is not None else c[2]) - min(R)), c[0]) for h in m.PL if m.team(h) != m.team(tgt) for c in F._by_agent.get(h, ())
         if c[5] == tgt and c[4] == "finished" and c[1] is not None and PR._base(F.sname(c[1])) == "Shadow Shroud"]
    return m.roles[min(C)[1]] if C and min(C)[0] <= 1.0 else None


def monks_at(E, monks, tgt, first, end=None):
    """What stopped each of the target's backline monks at the spike itself (the catalogue's section B; the match report: "their monks disabled or
    cast-prevented at the spike itself"), read at the first big hit and the time to react after it: `down` (knocked down inside the seconds his chance is
    looked for: when, from the first big hit, and by which skill), `dazed`, `disabled` (his prots and heals the enemy has disabled, by the disabling skill:
    `Forensics.disabled`), `hexed` (Shame: his next spell on an ally fails; Diversion: he does not cast through it, R-813), `spans` (for each hex and
    disabling skill the seconds it was on him, from the first big hit) and `thief` (Arcane Thievery or Arcane Larceny on him: one spell disabled, which one
    is not in the record; when it landed and when the spell returns, from the first big hit). Only the monks with something on them, and only those in
    reach of the target between the first big hit and the end of his chance (R-815: a monk out of range is no part of the reading); the interrupts that
    landed on them are the attempt's `pressure`."""
    from forensics import is_prot, is_heal
    F, m, out, u = E.F, E.m, [], first + REACT_S
    t1 = first + CHANCE_S if end is None else min(end, first + CHANCE_S)
    rel = lambda a_, b_: [round(a_ - first, 1), round(b_ - first, 1)]
    for h in monks:
        if h == tgt or not F.alive(h, first) or not F.in_reach(h, tgt, first, t1): continue
        row, spans = {}, {}
        kd = [k for k in F.kds_on(h, first - 2, first + CHANCE_S) if k[0] + 2 >= first]
        if kd:
            row["down"] = [round(kd[0][0] - first, 1), kd[0][2]]
            if kd[0][1] in m.PL: row["down_by"] = m.roles[kd[0][1]]
        if F.dazed_at(h, u): row["dazed"] = True
        dis = collections.OrderedDict()
        for sid in (m.A[h].get("bar") or []):
            by = F.disabled(h, sid, u) if sid else None
            if by and (is_prot(F.sdata(sid)) or is_heal(F.sdata(sid))):
                dis.setdefault(by, []).append(tname(F, sid))
                w = next(((a_, b_) for a_, b_, ids, nm_ in F._disables().get(h, ()) if nm_ == by and a_ <= u <= b_ and (ids is None or sid in ids)), None)
                if w: spans[by] = rel(*w)
        if dis: row["disabled"] = [[by, sk] for by, sk in dis.items()]
        hx = [n for n in (F.barred(h, "ally spell", u), F.barred(h, "skill", u)) if n]
        for key in ("ally spell", "skill"):
            for a_, b_, nm_ in F._bar.get((h, key), ()):
                if a_ <= u <= b_: spans[nm_] = rel(a_, b_)
        if hx: row["hexed"] = hx
        th = F.thieved(h, u)
        if th: row["thief"] = [th[0]] + rel(th[1], th[2])
        if spans: row["spans"] = spans
        if row: out.append({"who": m.roles[h], "id": h, **row})
    return out


END_HEAL_S = 0.2            # a heal that comes as an enchantment ends is its caster's heal row on him inside this long of the end the effects record gives it


def _effect_of(E, c, tgt):
    """The effect a finished cast (a row of `Forensics.casts`) put on tgt, by the effects record: (from, to, how it ended), or None where it holds none."""
    return next(((t0, t1, how) for t0, t1, _n, by, _fam, how, sid in _fx(E).get(tgt, ()) if by == c[0] and sid == c[1] and c[3] is not None and abs(t0 - c[3]) <= .35), None)


def _rule_val(sd, key, rank):
    """A figure of a skill at a rank, by its name in the skill data's progression (as `prot_would` reads it); a plain number is itself."""
    if isinstance(key, (int, float)): return float(key)
    v = next((p_["values"] for p_ in sd.get("prog") or [] if p_.get("name") == key), None)
    if v is None: raise KeyError(f"{sd.get('name')} has no figure named {key!r} in the skill data")       # R-460
    return float(v[min(int(rank), len(v) - 1)])


def landed_casts(E, casts, tgt, first, end, died):
    """The prots and heals of his team that landed on the target in the attempt (R-797: finished, and before he died), each with what it gave: a heal's
    healing as the replay records it, a prot's stopping from gvg.report's recap where it has one (the sum's `stopped`); None where neither is in the record.
    The healing is the healer's heal rows on him inside 0.3 s of the cast finishing (the heal itself, or its caster's Divine Favor) and, for a skill whose
    own heal comes as its enchantment ends (Patient Spirit by its text, `forensics.heal_after`; Shielding Hands by its rule's `end_heal`), his heal row on
    the target inside END_HEAL_S of the end the effects record gives that enchantment (`end_heal`; his mark on Men v NwAy, 4:14: "Doesn't patient heal
    for 114 here?": until 2026-11-28 only the Divine Favor was counted). A heal row no skill is named on is tied to a cast by time alone: a row that
    falls at the finish of another of his casts on the target is left to that cast. Checked against gvg.report's recaps (R-707: ENGINE_NOTES section 44).
    `did`: for a prot that takes a share off every hit (Aura of Faith), which gvg.report's recaps credit with nothing, what its own rule took off the
    hits that landed while it was up (what landed is what was left: landed x share / (1 - share)), at its caster's rank (the usual rank where
    gvg.report has none: `usual`). [{who, skill, at (seconds from the first big hit), healed, end_heal, did, kind}]."""
    from forensics import is_prot, is_heal, landed, heal_after, prot_rule
    import movepower
    F, m, out = E.F, E.m, []
    for c in casts:
        sd = F.sdata(c[1])
        k = "prot" if is_prot(sd) else "heal" if is_heal(sd) else None
        if k is None or not landed(c, end if died else None): continue
        got = sum(n for u, h, n in E.hl.get(tgt, ()) if h == c[0] and c[3] - .05 <= u <= c[3] + .3)
        row = {"who": m.roles[c[0]], "skill": tname(F, c[1]), "at": round(c[2] - first, 1), "kind": k}
        rule, ef = prot_rule(sd), None
        if rule and rule["kind"] in ("block", "full"): row["blocks"] = True       # a prot that blocks: gvg.report's recap counts the attacks it blocked
        if heal_after(sd) or (rule and rule.get("end_heal")):
            ef = _effect_of(E, c, tgt)
            if ef is not None and ef[1] <= end + END_HEAL_S:
                others = [x[3] for x in F._by_agent.get(c[0], ()) if x is not c and x[4] == "finished" and x[3] is not None and F.cast_on(x, tgt)]
                late = next((n for u, h, n in E.hl.get(tgt, ()) if h == c[0] and u > c[3] + .3 and abs(u - ef[1]) <= END_HEAL_S and not any(o - .05 <= u <= o + .3 for o in others)), None)
                if late: row["end_heal"] = round(late); got += late
        if rule and rule["kind"] == "share" and rule.get("less"):
            ef = ef or _effect_of(E, c, tgt)
            mine = movepower._ranks().get((E.rid, m.nm(c[0]))) or {}
            rank, usual = mine.get(sd.get("attr")), False
            if rank is None: rank, usual = usual_rank(tname(F, c[1]), sd.get("attr")), True
            if ef is not None and rank is not None:
                v = _rule_val(sd, rule["less"], rank) / 100
                hit = sum(x[1] for x in F.hits_on(tgt) if ef[0] - 1e-6 <= x[0] <= min(ef[1], end) + 1e-6)
                if v < 1: row["did"] = {"stopped": round(hit * v / (1 - v)), "share": round(100 * v), **({"usual": True} if usual else {})}
        row["healed"] = round(got) if got else None
        out.append(row)
    return sorted(out, key=lambda r_: (r_["at"], r_["who"], r_["skill"]))      # in the order they were cast, whoever asks (a kill attempt gives the prots before the heals, a death read on
                                                                               # its own gives them player by player: until 2026-11-28 the "Success:" line's order moved with which of the two read it)


def removal_saves(E, row, tgt, first, end, led):
    """On the death of tgt with Deep Wound left on him, for a monk's missed removal `row` (a chance of `Forensics.chances`, kind "deep wound"): for each
    removal he had ready, what taking it off would have done and whether it would have saved him (his mark on RACK v hdm, 2:11 and 6:15: "Draw would
    have given back 99 health and healed for X and saved the spike"; "say if the Deep Wound removal + healing/divine favour would have saved him").
    {skill: {"gives": the health Deep Wound gives back as it goes (nought where the removal would have landed before the Deep Wound did), "healed":
    what a cast of the skill healed him for on average this match (`Exec.per_use`; a Monk spell's Divine Favor where he never cast it and his rank is
    known; None where neither), "lives": True, False, or None where the sum of the death does not balance (WOULD_BALANCE), "by": the latest start in
    seconds from the first big hit that still saves him, "short": how far short}}. The sum is walked again with the removal landed: his health and his
    maximum both rise by what Deep Wound took, then the heal, as far as he had the health missing. An upper bound, as R-785 says of the prots.
    A removal that is a prot (one with a rule in `forensics.PROT_RULES`: Life Sheath) is read with its prot (his word of 2026-11-29: "it should account
    for the heal/prot/divine favour that would have come with the particular removal skill"): `prot_would` with the Deep Wound taken off as it lands;
    "stopped" and "healed" are then the prot's own, by its rule, and `unread` says a prot not read (no rank known, his health not in the replay)."""
    from forensics import prot_rule
    import movepower
    F, m, h, out = E.F, E.m, row.get("id"), {}
    if h is None or not led or led.get("start") is None or row.get("at") is None: return out
    ev = _sum_events(E, tgt, led, True)
    hp0, _lo, early0 = _sum_walk(E, tgt, led, ev)
    balanced = not early0 and hp0 <= WOULD_BALANCE
    F.deep_wound_at(tgt, led["from"])
    dw = list(F._dw.get(tgt, ()))
    s1, mx = led["to"], led.get("max")
    def walk(w, heal):
        on = next((a_ for a_, b_ in dw if a_ <= w <= b_ + .05), None)
        v = F.max_health(tgt, on - .6) if on is not None else None
        back = 0.0 if on is None else min(DEEP_WOUND_MAX, DEEP_WOUND_SHARE * v) if v else float(DEEP_WOUND_MAX)
        hp, lo, off = float(led["start"]), None, 0.0
        for u, o_, k, n in sorted(ev + [(w, 1, "off", 0.0)], key=lambda r: (r[0], r[1])):
            cap = (F.max_health(tgt, u) or mx or hp) + off
            if k == "off": off += back; cap += back; hp += back + max(0.0, min(heal, cap - hp - back))
            elif k in ("heal", "back"): hp += max(0.0, min(n, cap - hp))
            else: hp -= n
            if u >= w - 1e-6: lo = hp if lo is None else min(lo, hp)
        return hp, lo, back
    t0 = first + row["at"]
    grid = [round(t0 + i * SAVE_STEP_S, 2) for i in range(int(max(0.0, end - t0) / SAVE_STEP_S) + 1)]
    for nm in row.get("skills") or ():
        sid = next((x for x in (m.A[h].get("bar") or []) if x and F.sname(x) == nm), None)
        sd = F.sdata(sid) if sid is not None else {}
        act = lambda u, sd=sd: cast_s(sd) * (2 if "Spell" in (sd.get("type") or "") and F.dazed_at(h, u) else 1)
        pu = E.per_use(h, nm)
        heal = pu["healing"] if pu and not pu.get("unmeasured") and pu.get("healing") else None
        if heal is None and (sd.get("prof") or "") == "Monk" and "Spell" in (sd.get("type") or ""):
            rk = (movepower._ranks().get((E.rid, m.nm(h))) or {}).get("Divine Favor")
            heal = round(DIVINE_FAVOR * rk) if rk else None
        def at(u):
            if u + act(u) > end + 1e-6: return (False if balanced else None, None, 0.0)
            hp1, lo1, back = walk(u + act(u), float(heal or 0))
            if not balanced: return (None, None, back)
            left = min(lo1 if lo1 is not None else hp1, hp1 - max(hp0, 0.0))
            return (bool(left > 0), round(left), back)
        prot = None
        if prot_rule(sd) is not None:                     # the removal is a prot: what it stops and heals by its own rule, with the Deep Wound off as it lands
            prot = {}
            def at(u, prot=prot, nm=nm, act=act):
                if u + act(u) > end + 1e-6: return (False if balanced else None, None, 0.0)
                w = prot_would(E, h, nm, tgt, u, True, led, dw_off=True)
                if w.get("unread"): prot.setdefault(u, {"unread": True}); return (None, None, walk(u + act(u), 0.0)[2])
                prot.setdefault(u, {"stopped": w["stopped"], "healed": w["healed"]})
                return (w.get("lives"), w.get("left"), float(w["gives"]))
        a0 = at(t0)
        o = {"gives": round(a0[2]), "healed": heal, "lives": a0[0], "from": row["at"]}
        if prot is not None: o.update({"healed": None, **(prot.get(t0) or {})})
        if a0[0]:
            by = t0
            for u in grid[1:]:
                a1 = at(u)
                if not a1[0]: break
                by = u
            o["by"] = round(by - first, 2)
        elif a0[0] is False and a0[1] is not None: o["short"] = abs(a0[1])
        out[nm] = o
    return out


def _sum_events(E, tgt, led, died):
    """The events of an attempt's sum as `ledger` lays them out, for walking it again with a thing added: [(second, order, kind, amount)], what lands
    (hit, degen, dw) before what heals (heal, back) inside one tenth."""
    F, m = E.F, E.m
    s0, s1 = led["from"], led["to"]
    ev = [(x[0], 0, "hit", x[1]) for x in F.hits_on(tgt) if s0 < x[0] <= s1]
    ev += [(float(r[0]), 0, "degen", r[1]) for r in m.degen().cut(tgt, s0, s1)]
    F.deep_wound_at(tgt, s0)
    for a_, b_ in F._dw.get(tgt, ()):
        v = F.max_health(tgt, a_ - .6)
        c_ = min(DEEP_WOUND_MAX, DEEP_WOUND_SHARE * v) if v else float(DEEP_WOUND_MAX)
        if s0 < a_ <= s1: ev.append((a_, 0, "dw", c_))
        if s0 < b_ <= s1 and not (died and b_ >= s1 - .2): ev.append((b_ + .05, 2, "back", c_))
    ev += [(u, 1, "heal", n) for u, _h, n in E.hl.get(tgt, ()) if s0 < u <= s1]
    return sorted(ev, key=lambda r: (r[0], r[1]))


def _sum_walk(E, tgt, led, ev, heal=None):
    """Walk the sum from his health at its start: (his health at the end, the lowest it came from the added heal on, did it reach nought well before the
    end). `heal`: (second, amount) of one heal added, or a list of them (a heal that comes in two parts: Divine Favor with the cast, the skill's own
    healing when its enchantment ends, `forensics.heal_after`), each taken as far as he had the health missing for it."""
    F, s1, mx = E.F, led["to"], led.get("max")
    hp, lo, early = float(led["start"]), None, False
    heals = [] if not heal else sorted([heal] if isinstance(heal[0], (int, float)) else heal)
    for u, _o, k, n in (sorted(ev + [(h_[0], 1, "heal", h_[1]) for h_ in heals], key=lambda r: (r[0], r[1])) if heals else ev):
        if k in ("heal", "back"): hp += max(0.0, min(n, (F.max_health(tgt, u) or mx or hp) - hp))
        else: hp -= n
        if hp <= 0 and u < s1 - .3: early = True
        if heals and u >= heals[0][0] - 1e-6: lo = hp if lo is None else min(lo, hp)
    return hp, lo, early


def saves(E, row, tgt, first, end, led):
    """On the death of tgt (first big hit `first`, death `end`, the sum `led`), for a missed prot or heal `row` (a chance of `Forensics.chances`): for each
    skill the monk had ready, would it have saved him, and the latest second he could have begun it and still have saved him (the match report: "saved
    the spike if cast within Y s of the first big hit"). {skill: {"amount": what it stops and heals (a prot, `prot_would`) or heals (a heal: what a cast
    of it gave him on average this match, `Exec.per_use`), "lives": True, False, or None where the sum of this death does not balance (WOULD_BALANCE)
    or the skill is not read, "by": the latest start in seconds from the first big hit, "from": his first chance, "first": for a heal that does not
    save him at his first chance and does later, the first start that does, "short": how far short where it would not have saved him}}. A heal is walked through the sum as the prots are: added as it would have landed (its cast time, doubled under Daze),
    taken as far as he had the health missing. The latest start is looked for on a grid of SAVE_STEP_S. An upper bound, as R-785 says of the prots."""
    from forensics import heal_after
    import movepower
    F, m, h, out = E.F, E.m, row["id"], {}
    if not led or led.get("start") is None or row.get("at") is None: return out
    ev = _sum_events(E, tgt, led, True)
    hp0, _lo, early0 = _sum_walk(E, tgt, led, ev)
    balanced = not early0 and hp0 <= WOULD_BALANCE
    t0 = first + row["at"]
    grid = [round(t0 + i * SAVE_STEP_S, 2) for i in range(int(max(0.0, end - t0) / SAVE_STEP_S) + 1)]
    for nm in row.get("skills") or ():
        sid = next((x for x in (m.A[h].get("bar") or []) if x and F.sname(x) == nm), None)
        sd = F.sdata(sid) if sid is not None else {}
        act = lambda u: cast_s(sd) * (2 if "Spell" in (sd.get("type") or "") and F.dazed_at(h, u) else 1)
        if row["kind"] == "prot":
            def at(u):
                w = prot_would(E, h, nm, tgt, u, True, led)
                return None if w is None or w.get("unread") else (w.get("lives"), w.get("left"), {"stopped": w["stopped"], "healed": w["healed"]})
        else:
            pu = E.per_use(h, nm)
            amt = None if pu is None or pu.get("unmeasured") or not pu.get("healing") else pu["healing"]
            # a heal whose own healing comes when its enchantment ends (Patient Spirit, 2 s after it lands: `heal_after`) gives him only its caster's Divine
            # Favor with the cast; the rest counts only where it comes before he died (`later`: what comes after his death, `after` how long after the cast);
            # one that heals only as something sets it off (Vigorous Spirit) the same, its own healing never counted (`after` None)
            later = heal_after(sd)
            rk = (movepower._ranks().get((E.rid, m.nm(h))) or {}).get("Divine Favor") if later else None
            dfv = min(float(amt or 0), DIVINE_FAVOR * rk) if rk and (sd.get("prof") or "") == "Monk" and "Spell" in (sd.get("type") or "") else 0.0
            def at(u, amt=amt, later=later, dfv=dfv):
                if amt is None: return None
                w = u + act(u)
                parts = [(w, amt)] if not later else [p_ for p_ in ((w, dfv), (w + later if later > 0 else float("inf"), amt - dfv)) if p_[1] > 0]
                inside = [p_ for p_ in parts if p_[0] <= end + 1e-6]
                got = round(sum(p_[1] for p_ in inside))
                am = {"healed": amt} if not later else {"healed": got, **({"later": round(amt - got), "after": later if later > 0 else None} if got < amt else {})}
                if not balanced: return (None, None, am)
                hp1, lo1, _e = _sum_walk(E, tgt, led, ev, inside) if inside else (hp0, None, False)
                left = min(lo1 if lo1 is not None else hp1, hp1 - max(hp0, 0.0))
                return (bool(left > 0), round(left), am)
        a0 = at(t0)
        if a0 is None: out[nm] = None; continue
        o = {"amount": a0[2], "lives": a0[0], "from": row["at"]}
        g0 = 0
        if a0[0] is False and row["kind"] == "heal":
            # a heal is taken only as far as he has the health missing for it, so one cast at the monk's first chance can find him with nothing to take
            # and read "not enough on its own" where the same cast a moment later would have saved him (hook's Ranger, 9d84b1e6 21:07: Signet of
            # Rejuvenation at his first chance, beside a Patient Spirit that saves). The later starts are tried too: the first that saves him is kept
            # (`first`, seconds from the first big hit), with what the heal gives him there. A prot is not: begun later it only stops less.
            for i, u in enumerate(grid[1:], 1):
                if u + act(u) > end + 1e-6: break
                a1 = at(u)
                if a1 is not None and a1[0]: g0, a0 = i, a1; o.update(amount=a1[2], lives=True, first=round(u - first, 2)); break
        if a0[0]:
            by = grid[g0] if g0 else t0
            for u in grid[g0 + 1:]:
                if u + act(u) > end + 1e-6: break
                a1 = at(u)
                if a1 is None or not a1[0]: break
                by = u
            o["by"] = round(by - first, 2)
        elif a0[0] is False and a0[1] is not None: o["short"] = abs(a0[1])
        out[nm] = o
    return out


def interrupt_saves(E, tgt, led, damage):
    """Would an interrupt on one cast of a spike skill have saved him: the damage that cast did for its caster on average this match (`damage`) against
    what the sum of his death leaves him short. True, False, or None where the sum does not balance."""
    if not led or led.get("start") is None or damage is None: return None
    hp0, _lo, early0 = _sum_walk(E, tgt, led, _sum_events(E, tgt, led, True))
    return None if early0 or hp0 > WOULD_BALANCE else bool(damage + min(hp0, 0.0) > 0)


# ------------------------------------------------------------------ the pressure attempt (the catalogue's stage 4; R-741, R-749)
def pressure(E, atts):
    """Every pressure attempt of both teams, beside the spikes (`attempts`): a player kept in danger by the enemy for a while (`Forensics.danger`: his health at
    or under DANGER_HP for DANGER_KEPT_S or longer with DANGER_FIRE landing on him, hits and degen; the cut-offs set from the data, R-741), read to its own
    outcome (R-710): his death, his health back above the line, or the enemy leaving him alone. The record is shaped as a spike's so the same readings serve:
    the sum (`ledger`), the prots and heals cast on him with their seconds from its start, the chances his monks missed (`Forensics.chances`: a prot or a
    heal ready as the danger began, in reach, never cast on him before the outcome; the clock starts when the replay first finds him at or under the line,
    as it starts at the first big hit of a spike, R-748), and who landed what. `spikes`: the seconds of that team's spikes on him inside it (a spike that
    took him under the line, or one that tried to finish him: both records stand, the spike read as a spike). `after_spike`: it began inside a spike's
    own reading, so it is that attempt going on and is no second attempt in any count. A record: no play reads it."""
    from forensics import is_prot, is_heal, DANGER_FIRE, fit_line
    F, m = E.F, E.m
    F.casts()
    out = []
    for tgt in m.PL:
        tm_d = m.team(tgt); tm = 3 - tm_d
        if tm_d not in (1, 2): continue
        theirs = F.players(tm_d)
        monks = [h for h in theirs if h in E.monk]
        for ep in F.danger(tgt):
            t0, t1 = ep["t0"], ep["t1"]
            if t0 >= E.M.over or (ep["died"] and t1 >= E.M.over): continue          # the losing team recorded dying all at once as the match ends is no attempt (Moments.over)
            tk, rows = F.taken(tgt, t0 - DANGER_FIRE[1], t1)
            by = collections.Counter()
            for _, n, _k, src in rows:
                if isinstance(src, int) and src in m.PL: by[src] += n
            sp = [r for r in atts if r["tm"] == tm and r.get("id") == tgt and r["t"] - ATT_BEFORE_S <= t1 and t0 <= r["t"] + r["s"]]
            on_tgt = [c for h in theirs for c in F._by_agent.get(h, ()) if F.cast_on(c, tgt) and t0 - ATT_BEFORE_S <= c[2] <= t1]
            prots_up = [F.sname(e[3]) for e in m.o.get("effects") or [] if e[2] == "e" and e[5] == tgt and e[0] is not None and e[0] <= t0 * 10
                        and (e[1] is None or e[1] >= t0 * 10) and is_prot(F.sdata(e[3]))]
            led = ledger(E, tgt, t0, t1, ep["died"])
            missed = [_amounts(E, x, (tgt, t0, bool(ep["died"]), led)) for x in F.chances(tgt, t0, t1, {"prot": is_prot, "heal": is_heal}, monks=monks, died=bool(ep["died"]))]
            out.append({"t": round(t0, 1), "told": round(ep["told"], 1), "tm": tm, "team": m.tag[tm], "target": m.roles[tgt], "id": tgt, "kind": "pressure",
                        "target_class": "healer" if tgt in E.healer else "other", "killed": bool(ep["died"]), "how": ep["how"], "s": round(t1 - t0, 1),
                        "pact": (lambda pk: None if pk is None else m.roles[pk[0]])(F.pact_kill(tgt, t1) if ep["died"] else None),
                        "attackers": [m.roles[a] for a, _ in by.most_common()], "dmg": round(sum(tk.values())),
                        "spikes": [r["t"] for r in sp], "after_spike": next((r["t"] for r in sp if r["t"] <= ep["told"] <= r["t"] + r["s"]), None),
                        "prots_up": prots_up, "prots_cast": [[F.sname(c[1]), round(c[2] - t0, 1), outcome(c, t1 if ep["died"] else None)] for c in on_tgt if is_prot(F.sdata(c[1]))],
                        "heals_cast": [[F.sname(c[1]), round(c[2] - t0, 1), outcome(c, t1 if ep["died"] else None)] for c in on_tgt if is_heal(F.sdata(c[1]))],
                        "missed": missed, "ledger": led,
                        "good": monks_stopped(E, F.players(tm), [c for c in on_tgt if is_prot(F.sdata(c[1])) or is_heal(F.sdata(c[1]))], t0, t1 - t0),      # R-836, as on a spike: read to its end
                        "set": target_set(E, tgt, t0), "shroud": shroud_on(E, tgt, t0, min(t1, t0 + CHANCE_S)), "shroud_by": shroud_by(E, tgt, t0, min(t1, t0 + CHANCE_S)), "monks": monks_at(E, monks, tgt, t0),
                        "landed": landed_casts(E, on_tgt, tgt, t0, t1, bool(ep["died"])),
                        **({"target_dp": float(E.M.st.morale(tgt, t0))} if fit_line() else {})})      # the fifth round, F2: his morale as a figure at its start, as `tested_dp` on spikes
    return sorted(out, key=lambda r: r["t"])


def say_pressure(r, trig=None):
    """A pressure attempt in sentences (R-329): what it was, the sum, the chances his monks missed with the amount beside each (R-734), nothing ranked."""
    from forensics import DANGER_KEPT_S, danger_line_words
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    nm = lambda s_: s_.replace(" PvP", "")
    how = {"died": "he died", "escaped": f"his health came back above {danger_line_words()}", "left alone": "they left him alone", "the match ended": "the match ended"}[r["how"]]
    L = [f"{clk(r['t'])} {r['team']} keep the {r['target']} in danger (at or under {danger_line_words()} for {DANGER_KEPT_S} s or longer, with damage landing on him) for {r['s']} s: {how}"
         + (f" ({', '.join(r['attackers'][:5])})." if r["attackers"] else " (degen and NPCs only).")]
    if r.get("pact"): L.append(f"He died as the {r['pact']}, whom he had resurrected with Death Pact Signet, died: a pact kill (R-783).")
    if r.get("after_spike") is not None: L.append(f"It follows their spike on him at {clk(r['after_spike'])}: one attempt going on, not a second.")
    elif r["spikes"]: L.append("Their spike" + ("s" if len(r["spikes"]) > 1 else "") + " on him inside it: " + ", ".join(clk(t) for t in r["spikes"]) + ".")
    L.append(say_ledger(r["ledger"]))
    L.append(say_parts(r, trig))
    if r["prots_up"]: L.append(f"Prots on him as it began: {', '.join(nm(k) for k in r['prots_up'])}.")
    if r["prots_cast"] or r["heals_cast"]:
        L.append("Cast on him: " + "; ".join(f"{nm(n)} {abs(d)} s {'before' if d < 0 else 'after'} it began ({o})" for n, d, o in (r["prots_cast"] + r["heals_cast"])[:8]) + ".")
    for x in r["missed"]:
        if x["kind"] == "deep wound": continue             # said with the parts (`say_parts`)
        if x.get("chance"): L.append(f"Missed by the defence: {x['by']} had {', '.join(nm(k) for k in x['skills'])} ready, not cast on him before the outcome" + say_amounts(x) + ".")
        elif x.get("busy_on"): L.append(f"Not a chance: {x['by']} was busy on {x['busy_on']} (R-711).")
        elif x.get("out_of_energy"): L.append(f"Not a chance: {x['by']} was out of energy (R-681).")
        elif x.get("spiked"): L.append(f"Not a chance: {x['by']} was himself under a spike (R-747).")
        elif x.get("pressed"): L.append(f"Not a chance: {x['by']} was himself under pressure (R-790).")
        elif x.get("barred"): L.append(f"Not a chance: {x['by']}'s {', '.join(nm(k) for k in x['skills'])} could not be cast ({', '.join(x['barred'])}).")
        elif x.get("disabled"): L.append(f"Not a chance: {x['by']}'s {', '.join(nm(k) for k in x['skills'])} disabled by {', '.join(x['disabled'])}.")
    return " ".join(L)


# ------------------------------------------------------------------ what the records already show, read with the skill tags (the catalogue's stage 3)
# Each join of a hit to a cast was first checked against the raw record (R-707; 44 matches of the development set, 2026-11-27; ENGINE_NOTES section 44):
# a knockdown names its skill; a Cripple names none, so Harrier's is told from the hit; 91% of plain attacks finished under Empathy have a hit from the
# hex's caster on the attacker inside TRIGGER_JOIN_S (attack skills set it off too, so its hits are counted, not the attacks: `Forensics.trigger_rows`);
# 85% of spells finished under Backfire; the hits of one cast land in the tenth its cast finishes.
STANCE_FAULT = ("Frenzy", "Frenzied Defense", "Primal Rage")     # R-740, R-768: by name. Aggressive Refrain raises damage taken too (R-775): context until he says
STANCE_BLOCKS = ("Frenzied Defense",)    # R-832: a block and double damage at once: a fault only where spells landed while it was up (against attacks it stops more than it
                            # adds), and its own doing is then half of what those spells landed. A signet or a touch skill counts with the spells (no block stops them)
STRIP_HITS = ("Shatter Enchantment", "Chilblains", "Pain of Disenchantment", "Test of Faith", "Hex Eater Vortex")      # R-835: the strips that deal damage as they
                            # land (the tags' strips that add damage; Rip Enchantment and Corrupt Enchantment, which leave Bleeding or degen, are not: Claude's list).
                            # Kept on each strip's row as evidence; since R-840 it decides nothing: a strip counts by what it took (`strip_effective`)
BY_NAME = {"a spike: a prot stripped before the first big hit": "R-842", "one of his monks knocked down at the spike": "R-842",
           "Shadow Shroud, against the same team's other spikes": "R-849"}
                            # R-842: the readings he keeps by name though they fall short of the groups bar (range clear; 8 and 7 groups of 10 on the full run at
                            # 59c47b0), by the names of their rows in `cases.py attempts` section H. The bar stays as it is for everything else (`cases.X3_BUT`);
                            # the check is read again on every full run and said beside them, and one that reads backwards is brought to him (R-744). A strip
                            # before a burst is not among them (6 groups of 10: "I don't want to over rule on strip before burst so leave that one for now").
                            # R-849 (2026-11-28): Shadow Shroud is kept the same way, on its row against the same teams' other spikes (+10.1 points, 8 groups
                            # of 10; no enchantment can be cast under it, so no prots are held level), and is said on a death as the attack's good play
BLOCK_SHARE = 1 / 3         # R-831: a block is said, and tested, only where more than a third of the spike is attacks (his cut-off: no difference in kills at a third or less)
STANCE_EXTRA = {"Frenzy": (1 / 3, 1 / 2), "Primal Rage": (1 / 3, 1 / 2), "Frenzied Defense": (1 / 2, 1 / 2), "Aggressive Refrain": (0.29, 0.29)}
                            # the share of what landed that the skill added, from its text: "take 200..150% damage" (a third to a half of what landed, by his
                            # rank, which the replay does not hold), "take double damage" (half), -20 armour (hits 1.41 times as hard: 29% of what landed)
SHAME_LAG_S = 0.15          # the record writes the end of Shame's cast and the stop of the cast it fails up to a tenth apart either way
TRIGGER_JOIN_S = 0.3        # a trigger's own damage lands inside this long of the attack or cast that set it off
BALL_S = 0.15               # the hits of one cast on several players land inside this long of one another (the same tenth)
BALL_LAND_S = 1.0           # ... the first of them no later than this after the cast finished (4,860 of 4,968 in the tenth it finished; a projectile's flight the rest)
CHAIN_STEP_S = 0.5          # a cast that strikes "up to N other foes" (Invoke Lightning, Chain Lightning) strikes them one after another: the record sets each
                            # next foe this long after the one before (the development set, 1,326 casts that hit their target: of the caster's hits on other
                            # players in the 1.3 s after, 314 at 0.4 to 0.6 s and 111 at 0.9 to 1.1 s, 18 elsewhere, 3 in the target's own tenth; each
                            # of a spell's size, the median the same as the target's hit). Read inside BALL_S of each step.
CHAIN_N = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
CRIPPLE_CAST_S = 1.5        # a Cripple with another Cripple skill cast on him inside this long before it is that skill's, not Harrier's Grasp's
DW_LOOK_S = 20              # Deep Wound on the target is looked for from this long before the first big hit (it lasts up to 20 s)
HG = "Harrier's Grasp"
TRIGGER_SAY = {"bulls": "knocked down by Bull's Strike (it knocks down a moving foe, R-720)", "harriers": "Crippled by Harrier's Grasp (it Cripples a moving foe, R-721)",
               "empathy": "attacked through Empathy (R-736)", "backfire": "cast through Backfire (R-737)", "shame": "cast into Shame and lost the spell (R-739)",
               "diversion": "used a skill into Diversion (R-739)", "clumsiness": "attacked into Clumsiness (R-739)", "ineptitude": "attacked into Ineptitude (R-739)",
               "daze_left": "Daze left on a backline monk with a removal ready on another (R-725)"}


def tname(F, sid):
    """A replay skill's name as the tag file and the approved list spell it: the skill data's, without " (PvP)"."""
    if sid is None: return None
    return (F.sdata(sid).get("name") or F.sname(sid) or "").replace(" (PvP)", "")


def tag_of(F, sid): return tags().get(tname(F, sid))


def untagged(E):
    """The skills on this match's bars that the tag file lacks (R-767): counted and listed by each run, never read as doing nothing (R-460)."""
    F, m = E.F, E.m
    return sorted({tname(F, sid) or str(sid) for a in m.PL for sid in (m.A[a].get("bar") or []) if sid and tag_of(F, sid) is None})


def _fx(E):
    """Every effect that is not a condition, by the player it is on: [(from, to, skill name, caster, family, how it ended, skill id)]; family e enchantment, h hex,
    s stance, w weapon spell. One with no end recorded is read no longer than 30 s."""
    if getattr(E, "_fxi", None) is None:
        F, fx = E.F, collections.defaultdict(list)
        for e in E.m.o.get("effects") or []:
            if e[0] is None or e[2] == "c" or not e[3]: continue
            fx[e[5]].append((e[0] / 10, e[1] / 10 if e[1] is not None else e[0] / 10 + 30, tname(F, e[3]), e[4], e[2], e[6], e[3]))
        E._fxi = fx
    return E._fxi


def fx_up(E, a, name, t):
    return next((x for x in _fx(E).get(a, ()) if x[2] == name and x[0] <= t <= x[1]), None)


def removes_cond(sd):
    """Can this skill take a condition off another ally? From the reviewed tags (who each part lands on, R-772)."""
    t = tags().get((sd.get("name") or "").replace(" (PvP)", ""))
    return bool(t and "conditions" in t["removes"] and "ally" in str(t["on"].get("removes")))


def triggers(E):
    """The triggers a player walked into and the conditions left on a monk (sections A to C of the catalogue; stage 3), each one a row tied to no kill
    attempt and always listed on the play's row by kind, with its count and amount (R-745). A row is the player's own (`tm` his team):
      bulls       knocked down by Bull's Strike (the knockdown record names the skill; R-720 as amended by R-746: the hit proves he was moving)
      harriers    Crippled at a melee hit by an attacker with Harrier's Grasp up, no other Cripple skill cast on him then (R-721); `s` the seconds
      empathy     the hits Empathy did to him, one for every attack he made through it (`Forensics.trigger_rows`; R-736: the warrior's fault when his team
                  is defensive, the monk's for not removing it when it is offensive: said from the play's objective, `say_trigger`)
      clumsiness, ineptitude   an attack started with the hex on him (R-739)
      backfire    spells finished with Backfire on him and no Spirit Bond (R-737: a fault for the midline, not for a backline monk; `spirit_bond` counts
                  the casts made with Spirit Bond on him, never a fault)
      shame       a spell on an ally that failed to Shame, by the interrupt record's own skill (R-739; `seen`: how long the hex had been on him when
                  his cast stopped; `fault` only where he could have cancelled, R-830: the time to react or longer); diversion: a skill used as Diversion went (R-739)
      daze_left   a backline monk Dazed with a condition removal ready on another backline monk in reach, and no removal came (R-725)
    Spiteful Spirit and Visions of Regret are left out (R-739). `fault`: is it one by his rulings; `n` how many times, `amount` what it cost in damage."""
    import re
    from forensics import is_heal
    F, m = E.F, E.m
    F.casts()
    pl, fx, role, out = set(m.PL), _fx(E), m.roles, []
    dm = collections.defaultdict(list)
    for t, s, g, n in E.dm: dm[(s, g)].append((t, n))
    trg = F.trigger_rows()
    def row(t, a, kind, **kw): out.append({"t": round(t, 1), "tm": m.team(a), "team": m.tag[m.team(a)], "id": a, "who": role[a], "kind": kind, **kw})
    joined = lambda by, a, u, s=TRIGGER_JOIN_S: sum(n for x, n in dm.get((by, a), ()) if abs(x - u) <= s)
    for k in m.o.get("knockdowns") or []:
        if k[0] is not None and k[2] in pl and k[0] / 10 < E.M.over and tname(F, k[3]) == "Bull's Strike": row(k[0] / 10, k[2], "bulls", by=role.get(k[1]), n=1, fault=True)
    for e in m.o.get("effects") or []:
        if e[2] != "c" or e[7] != "crippled" or e[5] not in pl or e[0] is None or e[0] / 10 >= E.M.over: continue
        t, a = e[0] / 10, e[5]
        who = [b for b in pl if m.team(b) != m.team(a) and fx_up(E, b, HG, t) and any(abs(u - t) <= TRIGGER_JOIN_S for u, _ in dm.get((b, a), ()))]
        if not who: continue
        if any(c[5] == a and c[3] is not None and t - CRIPPLE_CAST_S <= c[3] <= t + TRIGGER_JOIN_S and tname(F, c[1]) != HG and "Crippled" in (F.sdata(c[1]).get("causes") or [])
               for b in pl if m.team(b) != m.team(a) for c in F._by_agent.get(b, ())): continue
        row(t, a, "harriers", by=role[who[0]], n=1, s=round(max(0.0, min((e[1] / 10 if e[1] is not None else t) - t, 20)), 1), fault=True)
    for a in pl:
        for t0, t1, name, by, fam, how, _sid in fx.get(a, ()):
            if fam != "h" or t0 >= E.M.over: continue
            if name == "Empathy":                           # each hit the hex did to him (`Forensics.trigger_rows`): one for every attack he made through it
                hit = [x for x in trg.get(a, ()) if x[3] == name and x[1] == by and t0 <= x[0] <= t1 + TRIGGER_JOIN_S]
                if hit: row(hit[0][0], a, "empathy", by=role.get(by), n=len(hit), amount=round(sum(x[2] for x in hit)), t1=round(hit[-1][0], 1), fault=True)
            elif name in ("Clumsiness", "Ineptitude"):
                u = next((u for u in E.att.get(a, ()) if t0 <= u <= t1), None)
                if u is not None: row(u, a, name.lower(), by=role.get(by), n=1, amount=round(joined(by, a, u, 1.0)), fault=True)
            elif name == "Backfire":
                sp = [c for c in F._by_agent.get(a, ()) if c[4] == "finished" and c[3] is not None and t0 <= c[3] <= t1 + TRIGGER_JOIN_S and "Spell" in (F.sdata(c[1]).get("type") or "")]
                sb = [c for c in sp if fx_up(E, a, "Spirit Bond", c[3])]
                bare = [c for c in sp if c not in sb]
                if sp: row(sp[0][3], a, "backfire", by=role.get(by), n=len(bare), amount=round(sum(x[2] for c in bare for x in trg.get(a, ()) if x[3] == name and x[1] == by and abs(x[0] - c[3]) <= TRIGGER_JOIN_S)), spirit_bond=len(sb),
                           skills=sorted({tname(F, c[1]) for c in bare}), monk=a in E.monk, fault=bool(bare) and a not in E.monk)
            elif name == "Diversion":
                c = next((c for c in F._by_agent.get(a, ()) if c[4] == "finished" and c[3] is not None and t0 <= c[2] and abs(c[3] - t1) <= 0.5), None)
                if c is not None: row(c[3], a, "diversion", by=role.get(by), n=1, skill=tname(F, c[1]), fault=True)
    # R-739: a spell lost to Shame, told by gvg.report's interrupt record, which names the hex as the skill that stopped the cast (`Forensics.stopped_by`).
    # Until 2026-11-28 it was told from the hex in the effects record, which holds none where the hex landed and went inside one tenth: on the development
    # set the record names Shame on all 126 casts the hex told and on 47 more. R-830 ("Fault only if monk could have cancelled with 0.2s reaction time"):
    # `seen` is how long the hex had been on him (from its caster's cast finishing) when his own cast stopped; a fault at REACT_S or longer. A spell begun
    # under the hex stops in the tenth it begins (128 of the 173), so there it is the time he had not to begin it; one under way as the hex landed
    # fails as it would have finished (45), and he could have cancelled it where the hex landed REACT_S or more before that
    for a in pl:
        for c in F._by_agent.get(a, ()):
            if c[4] != "interrupted" or c[3] is None or c[3] >= E.M.over: continue
            w = F.stopped_by(c)
            if not w or w[1] != "Shame" or w[0] not in pl: continue
            cf = max((x[3] for x in F._by_agent.get(w[0], ()) if x[4] == "finished" and x[3] is not None and x[5] == a and tname(F, x[1]) == "Shame" and x[3] <= c[3] + SHAME_LAG_S), default=None)
            seen = None if cf is None else max(0.0, round(c[3] - cf, 1))
            row(c[3], a, "shame", by=role.get(w[0]), n=1, skill=tname(F, c[1]), fault=bool(seen is None or seen >= REACT_S), seen=seen, began=round(c[2], 1),
                **({"on": role[c[5]], "on_id": c[5]} if c[5] in pl and c[5] != a and m.team(c[5]) == m.team(a) else {}))
    # R-725: Daze left on another monk (the one condition fault for monks beside Deep Wound on a spike target)
    for e in m.o.get("effects") or []:
        if e[2] != "c" or e[7] != "dazed" or e[5] not in E.monk or e[0] is None or e[0] / 10 >= E.M.over: continue
        a, t0 = e[5], e[0] / 10
        t1 = min(e[1] / 10 if e[1] is not None else t0 + 20, t0 + 20)
        if "removed" in str(e[6] or ""): continue
        others = [h for h in F.players(m.team(a)) if h in E.monk and h != a]
        ch = [x for x in F.chances(a, t0, t1, {"daze": removes_cond}, monks=others) if x.get("chance")] if others else []
        if ch: row(t0, a, "daze_left", n=1, s=round(t1 - t0, 1), by=[x["by"] for x in ch], skills=sorted({k for x in ch for k in x["skills"]}), fault=True)
    return sorted(out, key=lambda r: r["t"])


def say_trigger(r, objective=None, plain=False, foe=None):
    """A trigger row in a sentence. Empathy's fault is said from the play's objective (R-736). `plain`: the wording of a death's row (R-820, and his marks
    of Men v NwAy: no ruling numbers, and no "he was moving as it hit"; the label, Trigger Fault or Context, is the death's own: `death_lines`)."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    nm = lambda s_: (s_ or "").replace(" PvP", "")
    rule = lambda w: "" if plain else w
    k = r["kind"]
    # `foe`: the other team's name, given on a death's row, where the dying team's own players are said by role alone: "the Mesmer" was Crew's in "into the
    # Mesmer's Shame" and Men's own in "Mesmer threw Power Spike" in one row (the readability test of 2026-11-29, afternoon: Men v Crew 0:42)
    by = f"{foe}'s {r.get('by')}" if foe else f"the {r.get('by')}"
    if k == "bulls": return f"{clk(r['t'])} the {r['who']} is knocked down by {by}'s Bull's Strike" + rule(": he was moving as it hit (a fault, R-720)") + "."
    if k == "harriers": return f"{clk(r['t'])} the {r['who']} is Crippled for {r['s']} s at a hit by {by}, who had Harrier's Grasp up" + rule(": he was moving as it hit (a fault, R-721)") + "."
    if k == "empathy":
        whose = ("his own fault: his team was playing defensively" if objective == "defence" else "the monks' fault, for not removing it: his team was playing offensively" if objective == "offence"
                 else "the warrior's fault when his team is defensive, the monks' for not removing it when it is offensive")
        return f"{clk(r['t'])} the {r['who']} attacks {r['n']} time{'s' if r['n'] != 1 else ''} through {by}'s Empathy and takes {r['amount']} from it ({whose}{rule(', R-736')})."
    if k in ("clumsiness", "ineptitude"): return f"{clk(r['t'])} the {r['who']} attacks into {by}'s {k.capitalize()}" + (f" and takes {r['amount']}" if r.get("amount") else "") + rule(" (a fault, R-739)") + "."
    if k == "backfire":
        if not r["n"]: return f"{clk(r['t'])} the {r['who']} casts {r['spirit_bond']} spell{'s' if r['spirit_bond'] != 1 else ''} through {by}'s Backfire with Spirit Bond on him" + rule(": never a fault (R-737)") + "."
        return (f"{clk(r['t'])} the {r['who']} casts {r['n']} spell{'s' if r['n'] != 1 else ''} through {by}'s Backfire ({', '.join(nm(s) for s in r['skills'])}) and takes {r['amount']} from it"
                + ((": generally no fault for a backline monk, who sometimes has to cast through it" + rule(" (R-737)") + ".") if r.get("monk") else rule(": a fault for the midline (R-737)") + "."))
    if k == "shame":
        on = f" on the {r['on']}" if r.get("on") else ""
        if r.get("fault", True): return f"{clk(r['t'])} the {r['who']} casts {nm(r['skill'])}{on} into {by}'s Shame and loses it" + rule(" (a fault, R-739)") + "."
        return f"{clk(r['t'])} the {r['who']} loses {nm(r['skill'])}{on} to {by}'s Shame, which landed {r['seen']} s before the spell failed: no time to cancel" + rule(" (no fault, R-830)") + "."
    if k == "diversion": return f"{clk(r['t'])} the {r['who']} uses {nm(r['skill'])} into {by}'s Diversion" + rule(" (a fault, R-739)") + "."
    if k == "daze_left": return f"{clk(r['t'])} the {r['who']} is Dazed for {r['s']} s with a removal ready ({'; '.join(nm(b) for b in r['by'])}: {', '.join(nm(s) for s in r['skills'])}) and none comes" + rule(" (a fault, R-725)") + "."
    return ""


def balling(E):
    """Rule 7 (R-722, R-787): a team should almost never have more than 1 player hit by one cast that reaches adjacent foes, nearby foes or foes in the
    area. Every cast of a skill that damages its target and the foes adjacent to him, near him or in the area (the tags: adds damage on a foe, area
    target and adjacent, nearby or in the area, no trigger but Mind Burn's), finished on an enemy player, whose hits landed on two or more players in
    one tenth; and every scythe attack that did (a player who carries a scythe attack: his hits on two or more players in one tenth, outside those
    casts). An effect that stays on the ground (a storm, Ray of Judgment) is standing in area damage (R-735) and never balling too (R-793). A row is
    the team that was hit (`tm`): the players, the skill, `reach` (adjacent, nearby or in the area), `amount` what landed on the players beyond the
    cast's own target. Every reach is the fault (R-787; until then the adjacent reach alone, his rule naming adjacent damage).
    A cast whose text strikes "up to N other foes" lands on them one after another (`CHAIN_STEP_S`): its hits on other players are read at each step
    after the target's, as many steps as its text gives (`chain` on the row: the steps that landed on a player; a step on an NPC or a spirit has no
    row here, so a later step is read without the one before it)."""
    import re
    F, m = E.F, E.m
    F.casts()
    pl, role, out = set(m.PL), m.roles, []
    by_src = collections.defaultdict(list)
    for t, s, g, n in E.dm: by_src[s].append((t, g, n))
    def add(t, a, target, hit, skill, reach, chain=None):
        tm = m.team(target)
        out.append({"t": round(t, 1), "tm": tm, "team": m.tag[tm], "ids": sorted(hit), "who": sorted(role[x] for x in hit), "n": len(hit), "kind": "balled", "skill": skill, "by": role[a],
                    "target": role[target], "reach": reach, "amount": round(sum(v for k, v in hit.items() if k != target)), "fault": True, **({"chain": chain} if chain else {})})
    def steps(sid):
        x = re.search(r"up to (\w+) other foes", F.sdata(sid).get("desc") or "")
        return CHAIN_N.get(x.group(1), 0) if x else 0
    for a in pl:
        rows = by_src.get(a) or []
        ts, used = [r[0] for r in rows], set()
        for c in F._by_agent.get(a, ()):
            if c[4] != "finished" or c[3] is None or c[5] not in pl or m.team(c[5]) == m.team(a) or c[3] >= E.M.over: continue
            tg = tag_of(F, c[1])
            if (not tg or tg["reads"] != "read" or "adds damage" not in tg["parts"] or tg["on"].get("adds damage") != "foe" or tg["lasting"] or "target" not in tg["area"]
                    or (tg["trigger"] and tg["trigger"] != ["more energy"])): continue
            reach = "adjacent" if "adjacent" in tg["area"] else "nearby" if "nearby" in tg["area"] else "in the area" if "in the area" in tg["area"] else None
            if reach is None: continue
            win = rows[bisect.bisect_left(ts, c[3] - BALL_S):bisect.bisect_right(ts, c[3] + BALL_LAND_S)]
            first = next((r[0] for r in win if r[1] == c[5]), None)
            if first is None: continue
            hit = collections.defaultdict(float)
            for r in win:
                if abs(r[0] - first) <= BALL_S: hit[r[1]] += r[2]; used.add(round(r[0] * 10))
            chain = []
            for k in range(1, steps(c[1]) + 1):                # the foes struck after the target, a step apart: other players only (the target's own later hits are another skill's)
                at = first + k * CHAIN_STEP_S
                for r in rows[bisect.bisect_left(ts, at - BALL_S):bisect.bisect_right(ts, at + BALL_S)]:
                    if r[1] != c[5] and r[1] not in hit: hit[r[1]] += r[2]; used.add(round(r[0] * 10)); chain.append(k)
            if len(hit) >= 2: add(first, a, c[5], hit, tname(F, c[1]), reach, sorted(set(chain)))
        if any("Scythe" in (F.sdata(sid).get("type") or "") for sid in (m.A[a].get("bar") or []) if sid):
            tenth = collections.defaultdict(lambda: collections.defaultdict(float))
            for t, g, n in rows:
                if round(t * 10) not in used and t < E.M.over: tenth[round(t * 10)][g] += n
            for k in sorted(tenth):
                if len(tenth[k]) >= 2: add(k / 10, a, max(tenth[k], key=tenth[k].get), tenth[k], "a scythe attack", "adjacent")
    return sorted(out, key=lambda r: r["t"])


def say_balled(r):
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    return (f"{clk(r['t'])} the {r['by']}'s {r['skill']} on the {r['target']} hits {r['n']} of {r['team']} ({', '.join(r['who'])}): {r['amount']} landed on the "
            + ("other" if r["n"] == 2 else "others") + {"adjacent": " (a fault: they stood adjacent, R-722).", "nearby": " (a fault: they stood within its reach, nearby, R-787).",
                                                          "in the area": " (a fault: they stood within its reach, in the area, R-787)."}[r["reach"]])


def tagged_parts(E, atts, prs, trig):
    """Stage 3 on every kill attempt, added to its record in place (the spikes `atts`, the pressure attempts `prs`; `trig` the match's trigger rows):
      stance      the target's own skills that raised the damage he took while hits landed (the tags' `takes_more`): what landed while each was up and
                  the share of it the skill added, from its text; a fault for Frenzy, Frenzied Defense and Primal Rage (R-740, R-768)
      walked      the trigger rows on the target from ATT_BEFORE_S before it to its outcome (places in `trig`)
      dw          Deep Wound on him in the attempt: "none", "left" (still on him at the outcome) or "off" (taken off, or run out, before it)
      missed      gains the kind "deep wound" (R-725): Deep Wound still on him at the outcome and a backline monk with a condition removal ready, in
                  reach, who cast none on him (the one reading of a monk's chance, `Forensics.chances`); a fault by his ruling (R-744)
    and on a spike:
      into        what the target had up at the first big hit that an attack or a spell cannot go through: `blocks` (his effects whose text blocks
                  attacks: Aegis, Guardian, Mirage Cloak, a stance of his own) and `immune` (he cannot be the target of enemy spells: Spell Breaker,
                  Obsidian Flesh, Aegis); wards and spirits are not read (a ward has no record but its cast, a spirit no position: the limits).
                  `attacks` and `spells`: how many attacks and spells the spike threw at him (landed, aimed, or blocked by gvg.report's count): a
                  block is said, and tested, only against a spike with attacks in it, spell immunity only against one with spells
      deep_wound  R-751: was Deep Wound on him at the first big hit, when it came against that hit (`at`), and who of the spiking team in reach carried a
                  skill that gives it (`carried`); `missing` where it was carried and none was on him by CHANCE_S after the first big hit
    An attacker on another target (R-751) is not read: dropped for now (R-809)."""
    import re
    from common import CAST_R
    F, m = E.F, E.m
    F.casts()
    fx, role = _fx(E), m.roles
    block = re.compile(r"block|attacks against .{0,40}fail", re.I)
    immune = re.compile(r"cannot be the target of (enemy|hostile) spells", re.I)
    F.deep_wound_at(m.PL[0], 0)
    dw_fx = collections.defaultdict(list)
    for e in m.o.get("effects") or []:
        if e[2] == "c" and e[7] == "deep_wound" and e[0] is not None: dw_fx[e[5]].append((e[0] / 10, e[1] / 10 if e[1] is not None else e[0] / 10 + 20))
    for r in list(atts) + list(prs):
        tgt, t0, t1, tm = r["id"], r["t"], r["t"] + r["s"], r["tm"]
        rows = F.taken(tgt, t0 - .05, t1)[1]
        st, sp = collections.OrderedDict(), {}
        for x0, x1, name, _by, _fam, _how, _sid in fx.get(tgt, ()):
            tg = tags().get(name)
            if not tg or not tg.get("takes_more") or x1 < t0 or x0 > t1: continue
            n = sum(q[1] for q in rows if q[2] != "degen" and x0 <= q[0] <= x1)
            if n: st[name] = st.get(name, 0) + n
            if n and name in STANCE_BLOCKS:               # R-832: what spells landed while it was up (`Forensics.hits_on` tells a hit as an attack, a spell or neither)
                sp[name] = sp.get(name, 0) + sum(x[1] for x in F.hits_on(tgt) if max(x0, t0 - .05) <= x[0] <= min(x1, t1) and x[3] in ("spell", "skill"))
        r["stance"] = [{"skill": k, "landed": round(v), "spells": round(sp.get(k, 0)), "extra": [round(sp.get(k, 0) / 2)] * 2, "fault": sp.get(k, 0) > 0} if k in STANCE_BLOCKS else
                       {"skill": k, "landed": round(v), "extra": [round(v * STANCE_EXTRA.get(k, (0, 0))[0]), round(v * STANCE_EXTRA.get(k, (0, 0))[1])], "fault": k in STANCE_FAULT} for k, v in st.items()]
        r["walked"] = [i for i, x in enumerate(trig) if x["id"] == tgt and t0 - ATT_BEFORE_S <= x["t"] <= t1]
        on = [(s_, e_) for s_, e_ in dw_fx.get(tgt, ()) if s_ <= t1 and e_ >= t0]
        r["dw"] = "none" if not on else "left" if any(e_ >= t1 - .05 for _s, e_ in on) else "off"      # Deep Wound on him in the attempt: still on him at its outcome, or off before it
        if on and any(e_ >= t1 - .05 for _s, e_ in on):          # still on him at the outcome: nobody took it off
            first = max(t0, min(s_ for s_, _e in on))
            monks = [h for h in F.players(3 - tm) if h in E.monk]
            mx = F.max_health(tgt, first - .6)
            # `dw_why`: for every monk with no chance to take it off, why (the reasons `Forensics.chances` gives, and with `why` the monks it gives no
            # row: nothing carried, dead, out of reach, not ready, or a removal he did cast). A death says from it why Deep Wound left on him is no fault
            # (Men v Crew 2:04: the record held no reason, so the row could not say it). The `missed` rows are what they were.
            r["dw_why"] = []
            for x in F.chances(tgt, first, t1, {"deep wound": removes_cond}, monks=monks, why=True):
                if not x.get("chance"): r["dw_why"].append({k_: x[k_] for k_ in ("by", "skills", "none", "busy_on", "spiked", "pressed", "out_of_energy", "barred", "disabled", "no_time") if k_ in x})
                if "none" in x: continue
                x["gives"] = round(min(DEEP_WOUND_MAX, DEEP_WOUND_SHARE * mx)) if mx else DEEP_WOUND_MAX
                r["missed"].append(x)
        if r.get("kind") != "spike": continue
        up = [(x[2], F.sdata(x[6])) for x in fx.get(tgt, ()) if x[0] <= t0 <= x[1] and x[4] != "h"]         # his enchantments, stances and weapon spells: a hex on him is the enemy's (Defile Defenses speaks of blocking too)
        # what the spike was made of, so that a block is told only against attacks and spell immunity only against spells: the attacks that landed on him,
        # the attack skills aimed at him and the attacks gvg.report counts as blocked; the spells aimed at him and the spell hits that landed
        hx = [x for x in F.hits_on(tgt) if t0 - .05 <= x[0] <= t1 and x[2] in m.PL and m.team(x[2]) == tm]
        aimed = [c for a in F.players(tm) for c in F._by_agent.get(a, ()) if c[5] == tgt and c[1] is not None and t0 - ATT_BEFORE_S <= c[2] <= t1]
        n_att = sum(1 for x in hx if x[3] == "attack") + sum(1 for c in aimed if F.is_attack(c[1])) + int(((r.get("ledger") or {}).get("stopped") or {}).get("blocked") or 0)
        n_sp = sum(1 for x in hx if x[3] == "spell") + sum(1 for c in aimed if "Spell" in (F.sdata(c[1]).get("type") or ""))
        r["into"] = {"blocks": sorted({n_ for n_, sd in up if block.search(sd.get("desc") or "")}), "immune": sorted({n_ for n_, sd in up if immune.search(sd.get("desc") or "")}),
                     "attacks": n_att, "spells": n_sp}
        mine = F.players(tm)
        near = [a for a in mine if F.alive(a, t0) and _far(F.dist(a, tgt, t0)) <= CAST_R]
        carried = [f"{role[a]} {tname(F, sid)}" for a in near for sid in (m.A[a].get("bar") or []) if sid and "Deep Wound" in (F.sdata(sid).get("causes") or [])]
        app = [s_ for s_, e_ in dw_fx.get(tgt, ()) if t0 - DW_LOOK_S <= s_ <= t1 and e_ >= t0 - .05]
        had = any(s_ <= t0 + CHANCE_S and e_ >= t0 for s_, e_ in dw_fx.get(tgt, ()))
        r["deep_wound"] = {"on": any(s_ <= t0 <= e_ for s_, e_ in dw_fx.get(tgt, ())), "at": round(min(app, key=lambda s_: abs(s_ - t0)) - t0, 1) if app else None,
                           "carried": carried[:4], "missing": bool(carried) and not had}
    return atts, prs


def into_block(it):
    """R-831: the blocks a spike went into, said and tested only where more than BLOCK_SHARE of the spike is attacks (`into`'s `attacks` and `spells`: what it
    threw at him); a record older than those counts says them as before."""
    if not it or not it.get("blocks"): return None
    if "attacks" not in it: return it["blocks"]
    a, n = it["attacks"], it["attacks"] + (it.get("spells") or 0)
    return it["blocks"] if n and a > BLOCK_SHARE * n else None


def stance_words(s_):
    """A damage-raising stance in words, without its head or its status: what landed while it was up and the skill's own share (R-832 for a stance that blocks)."""
    lo, hi = s_["extra"]
    if "spells" in s_:
        return (f"{s_['skill']} up while {s_['spells']} from spells landed; about {lo} of that is the skill's own doing" if s_["fault"]
                else f"{s_['skill']} up while {s_['landed']} landed, none of it from spells")
    return f"{s_['skill']} up while {s_['landed']} of it landed; about {lo if lo == hi else f'{lo} to {hi}'} of that is the skill's own doing"


def say_parts(r, trig=None):
    """Stage 3's parts of a kill attempt in sentences: said in the sum, after the amounts (`say_attempt`, `say_pressure`, `say_fail`, a death)."""
    nm = lambda s_: (s_ or "").replace(" PvP", "")
    L = []
    for s_ in r.get("stance") or ():
        L.append("He had " + stance_words(s_)
                 + (" (a fault: a skill that raises the damage he takes, up during a kill attempt on him, R-740)." if s_["fault"]
                    else " (context: against attacks it blocks more than it adds, R-832)." if "spells" in s_ else " (context: it cannot be dropped at will, R-775)."))
    if trig is not None:
        for i in r.get("walked") or (): L.append("His own play in it: " + say_trigger(trig[i]))
    for x in r.get("missed") or ():
        if x["kind"] != "deep wound": continue
        if x.get("chance"): L.append(f"Missed by the defence: Deep Wound stayed on him to the end with {nm(x['by'])} holding {', '.join(nm(k) for k in x['skills'])} ready, in reach: taking it off gives back {x['gives']} health (a fault, R-725).")
    it = r.get("into") or {}
    bl, im = into_block(it), (it.get("immune") if it.get("spells", 1) else None)      # a block only where more than a third of the spike is attacks (R-831); immunity only against spells
    if bl or im:
        L.append("The spike went into " + " and ".join(p for p in ((f"{', '.join(bl)} (attacks blocked; {it['attacks']} attack{'s' if it['attacks'] != 1 else ''} in the spike)" if bl and "attacks" in it else f"{', '.join(bl)} (attacks blocked)" if bl else ""),
                                                                  (f"{', '.join(im)} (no enemy spell can target him)" if im else "")) if p)
                 + ", up on him at the first big hit.")
    dw = r.get("deep_wound")
    if dw:
        if dw["missing"]: L.append(f"No Deep Wound on him by the first big hits though the attack carried it in reach ({', '.join(dw['carried'])})" + (f"; it came {dw['at']} s after the first big hit." if dw["at"] is not None and dw["at"] > 0 else "."))
        elif dw["on"] or (dw["at"] is not None and dw["at"] <= CHANCE_S): L.append("Deep Wound was on him " + ("at the first big hit." if dw["on"] else f"{dw['at']} s after the first big hit."))
    pl_ = say_place(r)                                     # stage 5: his place, the monk who followed, standing in area damage, should have kited, the attack's snared frontline
    if pl_: L.append(pl_)
    return " ".join(L)


# ------------------------------------------------------------------ readings from positions (the catalogue's stage 5; R-724, R-735, R-741, R-746, R-803, R-804)
FLAIL_LOCK_S = 2            # R-724: a warrior in Flail for more than this long with nothing in melee reach (MELEE_R, measured: ENGINE_NOTES section 44)
POS_STEP_S = 0.5            # a position comes about once a second: reach is read every half second, from the sample nearest to it
AREA_BEAT_S = 0.25          # a hit of an effect that stays on the ground lands a whole number of its beats after its cast finished, to within this
DEEP_PAST = 1000            # too deep (R-741, R-804): a player this far past his own team's front line at the first big hit. From the data (`cases.py positions`): the
                            # one cut-off that best tells who dies from who survives; on the 564 counted matches (the full run at f2b8796) 46.5% of the attempts at or
                            # past it kill, 25.9% short of it, and the rule gives 1,000 or 950 without each group of matches in turn
FOLLOW_PAST = 450           # monk following (R-741, R-804, R-808): a backline monk this far past his own front line, behind a player who is too deep. The same rule on
                            # the attempts on backline monks, by the monk's own distance past the front line: 48.5% of those at or past it kill, 29.3% short of it. Not
                            # steady: without each group of matches in turn the rule gives 450 or 400 in five and nought in five (any monk level with his front line)
SNARED_MIN_S = 1.0          # a frontline attacker snared and out of melee reach of the target for less than this is not said
POSITIONS_PAUSED = True     # R-834 (2026-11-28): too deep and monk following are read and kept on every record as before, and said nowhere and shown in no report
                            # until he takes them up again ("too messy for now"); set False to bring both back as they were
POSITION_FAULTS = ()        # too deep and monk following are whys nobody ruled a fault: named a fault only once they pass the check on unseen matches (R-713;
                            # `cases.py positions`, section B). On the 564 counted matches neither passes (too deep +3.1 points like with like, +0.5 to +5.5, the
                            # right sign in 6 groups of 10; monk following +5.6, -0.1 to +11.8, 7 of 10). Flail lock is a fault by his ruling (R-744). Standing in
                            # area damage is set aside (R-807: `area_hits` is kept, nothing reads it) and should have kited is withdrawn (R-806)


_AREA = {}


def area_skill(F, sid):
    """(how long it lasts, the seconds between its hits) for a skill whose damage stays at a spot on the ground (the tags' `lasting`, adds damage on a foe; a
    trap goes off once and is none), else None. Both from the skill's own text; a text with no length stops the reading (R-460)."""
    import re
    name = tname(F, sid)
    if name not in _AREA:
        tg, sd, v = tags().get(name), F.sdata(sid), None
        if tg and tg["reads"] == "read" and tg["lasting"] and tg["on"].get("adds damage") == "foe" and "Trap" not in (sd.get("type") or ""):
            d = sd.get("desc") or ""
            secs, beat = re.search(r"(\d+) seconds", d), re.search(r"every (\d+) seconds", d)
            if not secs: raise ValueError(f"{name}: an effect that stays on the ground with no length in its text (R-460)")
            v = (int(secs.group(1)), int(beat.group(1)) if beat else 1)
        _AREA[name] = v
    return _AREA[name]


def _slows(name):
    """Is this a hex that slows the foe it is on (the tags; R-738's skills are left out, `not_snare`)?"""
    tg = tags().get(name)
    return bool(tg and tg["reads"] == "read" and "slows" in tg["parts"] and tg["on"].get("slows") == "foe" and not tg["not_snare"])


def _snare_at(E, a, t):
    """What slows player a at t: "Crippled" and the slowing hexes on him, by name."""
    out = ["Crippled"] if any(s0 <= t <= s1 for s0, s1 in E.crip.get(a, ())) else []
    return out + sorted({x[2] for x in _fx(E).get(a, ()) if x[4] == "h" and x[0] <= t <= x[1] and _slows(x[2])})


def _down_at(E, a, t):
    """Is player a knocked down at t (a knockdown holds him 2 s, as `Forensics.ready` reads it)?"""
    if getattr(E, "_kd", None) is None:
        E._kd = collections.defaultdict(list)
        for k in E.m.o.get("knockdowns") or []:
            if k[0] is not None: E._kd[k[2]].append(k[0] / 10)
    return any(k <= t <= k + 2 for k in E._kd.get(a, ()))


def area_hits(E, single=False):
    """The hits of every cast that stays on the ground, by the player they landed on: [(caster, player, skill, [(second, amount)])], a cast's hits in time
    order. The replay names no skill on a hit, so the hits of such a cast are its caster's damage rows on an enemy player a whole number of the skill's
    beats after the cast finished (to within AREA_BEAT_S), for as long as it lasts (`area_skill`), of the one amount most of those rows share (the effect
    does the same to him at every beat; a spell of the caster's own among them has another amount), and the rows for less on the very tenth those fall
    on (a prot on him cut the hit). One row at a whole second is as likely another
    spell of his, so a cast is read on a player from two such hits (`single`: from one, for the check against gvg.report's recaps, R-707). A row is one
    cast's only: an earlier cast takes it first."""
    F, m, M = E.F, E.m, E.M
    F.casts()
    by_src, out = collections.defaultdict(list), []
    for t, s_, g, n in E.dm: by_src[s_].append((t, g, n))
    for a in m.PL:
        rows = by_src.get(a) or []
        if not rows: continue
        ts, used = [r[0] for r in rows], set()
        for c in sorted((c for c in F._by_agent.get(a, ()) if c[4] == "finished" and c[3] is not None and c[1] is not None and c[3] < M.over), key=lambda c: c[3]):
            sk = area_skill(F, c[1])
            if not sk: continue
            secs, beat = sk
            per = collections.defaultdict(list)
            for i in range(bisect.bisect_left(ts, c[3] + beat - AREA_BEAT_S), bisect.bisect_right(ts, c[3] + secs + AREA_BEAT_S)):
                t, g, n = rows[i]
                k = round((t - c[3]) / beat)
                if i not in used and 1 <= k <= secs // beat and abs(t - c[3] - k * beat) <= AREA_BEAT_S: per[g].append((k, t, n, i))
            for g, L in per.items():
                amt = collections.Counter(x[2] for x in L).most_common(1)[0][0]
                beats = {}
                for k, t, n, i in L:
                    if n == amt and k not in beats: beats[k] = (t, n, i)
                if len(beats) < (1 if single else 2): continue
                at = {round((t - c[3] - k * beat) * 10) for k, (t, _n, _i) in beats.items()}          # the tenth of the beat its hits fall on
                for k, t, n, i in L:                       # a hit on that same tenth for less: a prot on him cut it
                    if n < amt and k not in beats and round((t - c[3] - k * beat) * 10) in at: beats[k] = (t, n, i)
                used.update(h[2] for h in beats.values())
                out.append((a, g, tname(F, c[1]), [beats[k][:2] for k in sorted(beats)]))
    return out


def _states(m, a, t):
    """The states of player a at the position samples either side of second t (i idle, m moving, a attacking, c casting, k knocked down, d dead), or None
    where there is none within 3 s on a side."""
    T = m.TR.get(str(a))
    if not T: return None
    i = bisect.bisect_right(T["t"], round(t * 10))
    if i == 0 or i >= len(T["t"]) or T["t"][i] - T["t"][i - 1] > 30: return None
    return T["st"][i - 1], T["st"][i]


def positions(E):
    """The faults read from positions that belong to no kill attempt (the catalogue's stage 5), each a row always listed on the play's row by kind, with its
    count and amount (R-745). A row is the player's own (`tm` his team):
      flail   Flail lock (R-724): a warrior in Flail for more than FLAIL_LOCK_S with nothing of the enemy, player or NPC, in melee reach (MELEE_R); `s` the
              seconds it lasted, `nearest` how near the nearest enemy came in them
    Standing in area damage is not read (set aside, R-807: `area_hits` is kept for when it comes back) and should have kited is withdrawn (R-806).
    The row is a fault by his ruling (`fault`)."""
    from pressure import MELEE
    F, m, M = E.F, E.m, E.M
    F.casts()
    pl, role, fx, out = set(m.PL), m.roles, _fx(E), []
    def row(t, a, kind, **kw): out.append({"t": round(t, 1), "tm": m.team(a), "team": m.tag[m.team(a)], "id": a, "who": role[a], "kind": kind, **kw, "fault": True})
    # Flail lock
    for a in pl:
        st = [x for x in fx.get(a, ()) if x[2] == "Flail" and x[4] == "s" and x[0] < M.over]
        if not st: continue
        foes = [b for b in range(len(m.A)) if (b in pl and m.team(b) != m.team(a)) or (b not in pl and m.A[b].get("npc") and m.A[b].get("team") not in (None, m.team(a)))]
        for x in st:
            t0, t1, run = x[0], min(x[1], M.over), None
            def close(u, run):
                if run is not None and u - run[0] > FLAIL_LOCK_S: row(run[0], a, "flail", n=1, s=round(u - run[0], 1), nearest=None if run[1] is None else round(run[1]))
            u = t0
            while u <= t1 + 1e-6:
                if not F.alive(a, u): break
                near = min((d_ for d_ in (F.dist(a, b, u) for b in foes if F.alive(b, u)) if d_ is not None), default=None)
                if near is None or near > MELEE_R: run = [u, near] if run is None else [run[0], near if run[1] is None else run[1] if near is None else min(run[1], near)]
                else: close(u, run); run = None
                u += POS_STEP_S
            close(min(u, t1), run)
    return sorted(out, key=lambda r: (r["t"], r["id"], r["kind"]))


POSITION_SAY = {"flail": "Flail lock: in Flail with nothing in melee reach (R-724)"}


def say_position(r):
    """A row of `positions` in a sentence."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    k = r["kind"]
    if k == "flail":
        return (f"{clk(r['t'])} the {r['who']} is in Flail for {r['s']} s with nothing in melee reach"
                + ("" if r.get("nearest") is None else f" (the nearest enemy {r['nearest']} away at its nearest)") + ": Flail lock (a fault, R-724).")
    return ""


def place_at(E, a, t):
    """Where player a stands against his own team's front line at t (too deep, R-741, R-804). His team in the fight: he and the team mates in a fight with an
    enemy player he is in a fight with (`Moments.linked`, the one reading of who is in which fight). The line runs from the middle of those team mates to
    the middle of those enemies; the front line is the most forward of the team mates who is no backline monk (a monk stands behind it: he does not make
    it). `past`: how far a stands beyond that player along the line (negative: behind him), `front` that player, `monk` a's distance to his nearest other
    backline monk alive, `backline` whether a is one himself, `too_deep`: at or past DEEP_PAST. None where he is in no fight or his position is not
    recorded; `alone` where no team mate but backline monks is in the fight with him (no front line to be past: a decision, not execution).
    `_line`: the projections, for `followed`."""
    import math, statistics
    M, m = E.M, E.m
    u, tm = max(0, min(int(round(t)), M.T)), m.team(a)
    P, AL = M.P, M.AL
    if not AL[a][u] or not P[a][u]: return None
    foes = [b for b in M.st.players[3 - tm] if AL[b][u] and P[b][u] and M.linked(a, b, u)]
    if not foes: return None
    mates = [b for b in M.st.players[tm] if b != a and AL[b][u] and P[b][u] and any(M.linked(b, f, u) for f in foes)]
    line = [b for b in mates if b not in E.monk]
    if not line: return {"alone": True}
    cx = (statistics.fmean(P[b][u][0] for b in mates), statistics.fmean(P[b][u][1] for b in mates))
    cf = (statistics.fmean(P[b][u][0] for b in foes), statistics.fmean(P[b][u][1] for b in foes))
    n = math.dist(cx, cf)
    if n < 1: return None
    ax = ((cf[0] - cx[0]) / n, (cf[1] - cx[1]) / n)
    pr = {b: (P[b][u][0] - cx[0]) * ax[0] + (P[b][u][1] - cx[1]) * ax[1] for b in mates + [a]}
    lead = max(line, key=pr.get)
    past = pr[a] - pr[lead]
    dm = [math.dist(P[a][u], P[b][u]) for b in M.st.players[tm] if b != a and b in E.monk and AL[b][u] and P[b][u]]
    return {"past": round(past), "front": m.roles[lead], "monk": round(min(dm)) if dm else None, "backline": a in E.monk, "too_deep": bool(past >= DEEP_PAST),
            "_line": (pr, line, u)}


def followed(E, a, pa):
    """Monk following (R-804): backline monk a, with his place `pa` (`place_at`), stands behind a team mate who is too deep (DEEP_PAST or more past the
    front line the rest of the team makes, told without that player and without monks), himself FOLLOW_PAST or more past that same front line, with
    that player in reach (CAST_R). {"who": the player he followed, "past": how far that player is past the rest, "monk_past": how far the monk is,
    "dist": between them}, or None."""
    import math
    from common import CAST_R
    if a not in E.monk or not pa or "_line" not in pa: return None
    pr, line, u = pa["_line"]
    best = None
    for p in line:
        rest = [pr[b] for b in line if b != p]
        if not rest: continue
        v = pr[p] - max(rest)
        if v >= DEEP_PAST and pr[a] < pr[p] and pr[a] - max(rest) >= FOLLOW_PAST and (best is None or v > best[0]): best = (v, p, max(rest))
    if best is None: return None
    d_ = math.dist(E.M.P[a][u], E.M.P[best[1]][u])
    if d_ > CAST_R: return None
    return {"who": E.m.roles[best[1]], "past": round(best[0]), "monk_past": round(pr[a] - best[2]), "dist": round(d_)}


def position_parts(E, atts, prs, pos):
    """Stage 5 on every kill attempt, added to its record in place (the spikes `atts`, the pressure attempts `prs`; `pos` the match's rows of `positions`):
      place     the target's place against his own front line at the first big hit (`place_at`): `past`, `front`, `monk`, `too_deep`; `alone`; or None
      followed  on a backline monk: the too-deep team mate he stood behind, past his own front line (`followed`), or None
      snared    a why, not a fault (R-804): the attacking team's frontline in the fight with the target, each one slowed (Crippled, or a slowing hex on
                him: `_snare_at`) and out of melee reach of the target for SNARED_MIN_S or longer of the attempt: `s` those seconds, `of` the attempt's
                length, `by` what slowed him, `dist` his middle distance to the target in them
      crits_moving  context, never a fault (R-746, R-792): the critical hits of melee attackers that landed on the target while he was moving (the
                position samples either side of the hit both moving): `n`, `amount`; None where none. A moving foe hit from behind always takes a
                critical hit, but the hit names no direction, and tried on 87 matches about 4 in 10 of these would have been critical anyway"""
    import statistics
    from pressure import MELEE
    F, m, M = E.F, E.m, E.M
    role, pl = m.roles, set(m.PL)
    for r in list(atts) + list(prs):
        tgt, t0, t1, tm = r["id"], r["t"], r["t"] + r["s"], r["tm"]
        pa = place_at(E, tgt, t0)
        r["followed"] = followed(E, tgt, pa)
        r["place"] = None if pa is None else {k: v for k, v in pa.items() if not k.startswith("_")}
        sn, u0 = [], max(0, min(int(t0), M.T))
        for a in F.players(tm):
            if E.line(m, a) != "frontline" or not M.AL[a][u0] or not M.linked(a, tgt, u0): continue
            secs, ds, by, u = 0.0, [], set(), t0
            while u <= t1 + 1e-6:
                if not F.alive(a, u): break
                w, d_ = _snare_at(E, a, u), F.dist(a, tgt, u)
                if w and d_ is not None and d_ > MELEE_R: secs += POS_STEP_S; ds.append(d_); by.update(w)
                u += POS_STEP_S
            if secs >= SNARED_MIN_S: sn.append({"who": role[a], "s": round(secs, 1), "of": round(t1 - t0, 1), "by": sorted(by), "dist": round(statistics.median(ds))})
        r["snared"] = sn
        cm = [h for h in F.hits_on(tgt) if t0 - .05 <= h[0] <= t1 and h[7] and h[3] == "attack" and h[2] in pl and m.A[h[2]].get("p") in MELEE and _states(m, tgt, h[0]) == ("m", "m")]
        r["crits_moving"] = {"n": len(cm), "amount": round(sum(h[1] for h in cm))} if cm else None
    return atts, prs


def say_place(r, who="He"):
    """Stage 5's parts of a kill attempt (or of a death) in sentences: his place, the monk who followed, his own rows, the attack's snared frontline."""
    L = []
    pa = r.get("place")
    status = lambda k: "a fault" if k in POSITION_FAULTS else "a why: named a fault only once it passes on unseen matches, R-713"
    if pa and pa.get("too_deep") and not POSITIONS_PAUSED:
        L.append(f"{who} was too deep: {pa['past']} past his own front line (the {pa['front']}) at the first big hit"
                 + (f", his nearest monk {pa['monk']} away" if pa.get("monk") is not None else ", no monk of his alive") + f" (R-741, R-804; {status('too deep')}).")
    fo = None if POSITIONS_PAUSED else r.get("followed")
    if fo: L.append(f"{who} had followed the {fo['who']}, who was too deep ({fo['past']} past the rest of the front line): the monk stood {fo['monk_past']} past it himself, {fo['dist']} from him "
                    f"(monk following, R-804; {status('monk following')}).")
    for x in r.get("snared") or ():
        L.append(f"The attack's {x['who']} was slowed ({', '.join(x['by'])}) and out of melee reach for {x['s']} s of the {x['of']} ({x['dist']} from the target): a why, not a fault (R-804).")
    cm = r.get("crits_moving")
    if cm: L.append(f"Context, never a fault (R-746): {cm['n']} critical melee hit{'s' if cm['n'] != 1 else ''} for {cm['amount']} landed on him while he was moving (about 4 in 10 of such hits are critical anyway).")
    return " ".join(L)


# ------------------------------------------------------------------ the even 8v8's row (the catalogue's stage 4; R-731)
EVEN_GAP_S = 4              # one reading missed (the fights are read every other second) does not end an even 8v8
EVEN_N = (8, 7)             # the even fights that get a row: 8v8 (R-731) and 7v7 (R-781)
MAIN_EVEN_N = (6, 5, 4, 3, 2)   # ... and the even main fight of 6 v 6 or fewer while a split is out (R-914, amending R-868): `main_even_rows`


def even_rows(E, plays, ATT=None, PRS=None, D=None, FL=None, CT=None):
    """R-731: an even 8v8 with no flag, split or numbers difference has no play and no job, and both teams are read as trying to kill. One execution-only
    row for each such stretch of a fight (never a decision: R-557; kept beside the plays as `flag_cost[rid].even`, no play reads it): every one of the sixteen
    players alive and in one fight (`Moments.fights`), not a stand-off (`Moments.standoff_at`: main teams standing off are not a fight, R-405), for JOIN_S or
    longer (the time after which a player counts in a fight, R-350), one missed reading allowed. "No other job": the seconds inside a play of either team
    are that play's and are left to it (a fight is told once), so a row is the part of the stretch no play covers, where that part is itself JOIN_S or
    longer; `under` names the plays that took the rest. Each row: both teams' measures over it with the objective to kill (`Exec.side`, as on a play), and
    the kill attempts, deaths, failed spikes and casts caught of each team inside it, as places in the match's lists."""
    from common import JOIN_S
    M, m = E.M, E.m
    step = EXEC_STEP
    P1, P2 = set(M.st.players[1]), set(M.st.players[2])
    if len(P1) != 8 or len(P2) != 8: return []
    # R-781: an even 7v7 is covered as the even 8v8 is ("if both teams leave a player waiting back for several minutes, the 7v7 objective is the same as the
    # 8v8 objective"): the largest fight on the map with seven or eight a side, the same number on both. A stretch is read at one number: an 8v8 that
    # becomes a 7v7 is two stretches, each JOIN_S or longer by itself.
    ok = collections.defaultdict(list)
    for t in range(0, int(min(M.T, M.over)) + 1, step):
        g = next((g for g in M.fights(t) if g["n"][1] == g["n"][2] and g["n"][1] in EVEN_N), None)
        if g is not None and M.standoff_at((P1 | P2) if g["n"][1] == 8 else (g["ids"][1] | g["ids"][2]), t) is None: ok[g["n"][1]].append(t)
    runs = []
    for k in sorted(ok, reverse=True):
        cur = None
        for t in ok[k]:
            if cur is not None and t - cur[1] <= EVEN_GAP_S: cur[1] = t
            else:
                if cur is not None: runs.append(cur)
                cur = [t, t, k]
        if cur is not None: runs.append(cur)
    covered = sorted((int(p["t0"]), int(p["t1"]), p["play"]) for p in plays)
    out = []
    for a, b, k in runs:
        b += step
        if b - a < JOIN_S: continue
        free, u, under = [], a, set()
        for c0, c1, kind in covered:
            if c1 <= a or c0 >= b: continue
            under.add(kind)
            if c0 > u: free.append((u, min(c0, b)))
            u = max(u, c1)
        if u < b: free.append((u, b))
        for t0, t1 in free:
            if t1 - t0 < JOIN_S: continue
            rid = m.o["meta"]["id"]
            row = {"id": f"{rid[:8]}-even_{k}v{k}-{t0}", "rid": rid, "play": f"even {k}v{k}", "n": k, "t0": t0, "t1": t1, "s": t1 - t0, "fight": [a, b], "under": sorted(under),
                   "objective": "offence", "teams": [m.tag[1], m.tag[2]], "sides": {}}
            for tm, X, Y in ((1, P1, P2), (2, P2, P1)):
                sd = {"measures": E.side(X, Y, t0, t1, "offence")}
                if ATT is not None: sd["attempts"] = [i for i, r in enumerate(ATT) if r["tm"] == tm and t0 <= r["t"] <= t1]
                if PRS is not None: sd["pressure"] = [i for i, r in enumerate(PRS) if r["tm"] == tm and t0 <= r["t"] <= t1]
                if D is not None: sd["deaths"] = [i for i, d in enumerate(D) if d["tm"] == tm and t0 <= d["t"] <= t1]
                if FL is not None: sd["fails"] = [i for i, d in enumerate(FL) if d["tm"] == tm and t0 <= d["t"] <= t1]
                if CT is not None: sd["caught"] = [i for i, c in enumerate(CT) if c["fault"] and c["tm"] == tm and t0 <= c["t"] <= t1]
                row["sides"][m.tag[tm]] = sd
            out.append(row)
    return out + main_even_rows(E, plays, ATT, PRS, D, FL, CT)


def main_even_rows(E, plays, ATT=None, PRS=None, D=None, FL=None, CT=None):
    """R-914 (amending R-868): the main fight while a split is out. An even main fight of 6 v 6 or fewer gets an execution row, read as R-731 reads an even
    8v8 (both teams trying to kill) "unless the play's job says otherwise". The main fight is the one fight both teams' main teams stand in (`Moments._tl`,
    as the numbers record reads it), the same number a side, not a stand-off, while a told split of either team is out (`M._split_at`, set by
    `jobs.split_plays`: its players on the enemy's ground at that second), for JOIN_S or longer, one missed reading allowed, read at one number as an 8v8
    is. "Unless the play's job says otherwise": a split out always has plays over those seconds (its own, and the plays of the runners), so here a play
    takes the seconds only where it is a play of the main fight itself: its own players (`Exec.players`) are half or more of its team's side of that fight
    ("Kill at the main fight", a hold, a numbers play, a boost conceded for kills). Such a play has its own job and its own execution record; the row is
    the part of the stretch no such play holds, where that part is JOIN_S or longer. `under` names the plays that took the rest, `splits` the splits out.
    Each row as an even 8v8's, read for the players of the fight alone (`ids`): the measures of each side against the other, and the kill attempts,
    deaths, failed spikes and casts caught of the fight's own players. Kept with the even 8v8's rows (`flag_cost[rid].even`); no play reads it."""
    from common import JOIN_S, SPLIT_STEP
    M, m = E.M, E.m
    step = EXEC_STEP
    if step != SPLIT_STEP: raise RuntimeError("main_even_rows: the fights and the numbers record are read at different steps (R-460)")
    if getattr(M, "_split_at", None) is None: raise RuntimeError("main_even_rows: the told splits are not read yet (jobs.plays first; R-460)")
    tl = M._tl()
    ok = collections.defaultdict(list)
    for t in range(0, int(min(M.T, M.over)) + 1, step):
        sp = sorted(s_["name"] for s_ in M._split_at if t in s_["at"] and s_["at"][t][0])
        if not sp: continue
        r1, r2 = tl[t][1], tl[t][2]
        if not r1["main"] or not r2["main"] or r1["main"][0] != r1["main"][1] or r1["main"][0] not in MAIN_EVEN_N: continue
        g = next((g for g in M.fights(t) if g["ids"][1] == r1["ids"] and g["ids"][2] == r2["ids"]), None)      # one fight, both main teams in it
        if g is None or M.standoff_at(g["ids"][1] | g["ids"][2], t) is not None: continue
        ok[g["n"][1]].append((t, g["ids"][1], g["ids"][2], sp))
    runs = []
    for k in sorted(ok, reverse=True):
        cur = None
        for t, i1, i2, sp in ok[k]:
            if cur is not None and t - cur["b"] <= EVEN_GAP_S: cur["b"] = t; cur[1] |= i1; cur[2] |= i2; cur["sp"] |= set(sp)
            else:
                if cur is not None: runs.append(cur)
                cur = {"a": t, "b": t, "k": k, 1: set(i1), 2: set(i2), "sp": set(sp)}
        if cur is not None: runs.append(cur)
    held = []                                               # each play with the players its execution is read for
    for p in plays:
        w = E.players(p)
        if w is not None: held.append((int(p["t0"]), int(p["t1"]), p["play"], p["tm"], set(w[0])))
    held.sort(key=lambda h: h[:3])
    out, rid = [], m.o["meta"]["id"]
    for r in runs:
        a, b, k = r["a"], r["b"] + step, r["k"]
        if b - a < JOIN_S: continue
        free, u, under = [], a, set()
        for c0, c1, kind, tm, X in held:
            if c1 <= a or c0 >= b or len(X & r[tm]) * 2 < k: continue
            under.add(kind)
            if c0 > u: free.append((u, min(c0, b)))
            u = max(u, c1)
        if u < b: free.append((u, b))
        for t0, t1 in free:
            if t1 - t0 < JOIN_S: continue
            row = {"id": f"{rid[:8]}-even_{k}v{k}-{t0}", "rid": rid, "play": f"even {k}v{k}", "n": k, "t0": t0, "t1": t1, "s": t1 - t0, "fight": [a, b], "under": sorted(under),
                   "objective": "offence", "teams": [m.tag[1], m.tag[2]], "main": True, "splits": sorted(r["sp"]),
                   "ids": {m.tag[1]: sorted(r[1]), m.tag[2]: sorted(r[2])}, "sides": {}}
            for tm in (1, 2):
                X, Y = r[tm], r[3 - tm]
                sd = {"measures": E.side(sorted(X), sorted(Y), t0, t1, "offence")}
                if ATT is not None: sd["attempts"] = [i for i, x in enumerate(ATT) if x["tm"] == tm and x["id"] in Y and t0 <= x["t"] <= t1]
                if PRS is not None: sd["pressure"] = [i for i, x in enumerate(PRS) if x["tm"] == tm and x["id"] in Y and t0 <= x["t"] <= t1]
                if D is not None: sd["deaths"] = [i for i, d in enumerate(D) if d["tm"] == tm and d["id"] in X and t0 <= d["t"] <= t1]
                if FL is not None: sd["fails"] = [i for i, d in enumerate(FL) if d["tm"] == tm and d["id"] in Y and t0 <= d["t"] <= t1]
                if CT is not None: sd["caught"] = [i for i, c in enumerate(CT) if c["fault"] and c["tm"] == tm and c["id"] in X and t0 <= c["t"] <= t1]
                row["sides"][m.tag[tm]] = sd
            out.append(row)
    return out


# ------------------------------------------------------------------ casting into a ready interrupt (the catalogue's stage 1; R-743)
def caught(E):
    """Every cast into a ready interrupt, of every player (R-743 as amended by R-789): the cast was interrupted, the skill is one worth interrupting (either
    side of the approved list, `worth`), and the interrupt that stopped it was ready when the cast began: off recharge, in range, its thrower free to
    act, and able to stop that kind of skill (the reading of an interrupt chance on a spike skill: `can_stop`, `intr_range`, `Forensics.ready`). The
    interrupter and his skill are the replay's own interrupt record for that cast. A cast stopped by something he could not see ready as he began (a
    knockdown, Shame already on him, an interrupt that came off recharge during the cast, a skill that is no interrupt thrown on demand) is not one.
    Each row is context, kept for the report (how often a player, a non-monk too, casts into interrupts over the match: `caught_by_player`). `monk`:
    the caster is a backline monk (told by his bar, R-698; R-743: "generally only for the backline"). `fault`: a backline monk's, caught inside the
    kill attempt that killed a player of his team, himself or the player he was casting for (R-789, R-793): set by `deaths`, which lists it on that
    death; False until then. A record: no play reads it."""
    F, m = E.F, E.m
    F.casts()
    listed = worth("offensive") | worth("defensive") | worth("flag")
    is_intr = lambda sd: intr_kind(sd) is not None
    irs = collections.defaultdict(list)                    # caster -> [(second, interrupter, interrupt skill)]
    for i in m.o.get("interrupts") or []:
        if i[0] is not None: irs[i[3]].append((i[0] / 10, i[1], i[2]))
    out = []
    for a in sorted(m.PL):
        if m.team(a) not in (1, 2): continue
        foes = {f: _role_skills(F, f, is_intr) for f in F.enemies(a)}
        for c in F._by_agent.get(a, ()):
            if c[4] != "interrupted" or c[1] is None or c[3] is None: continue
            sd_c = F.sdata(c[1])
            if (sd_c.get("name") or "").replace(" (PvP)", "") not in listed: continue
            t = c[2]
            row = next(((by, sk) for u, by, sk in irs.get(a, ()) if abs(u - c[3]) <= .3 and by in foes), None)
            if row is None: continue
            by, sk = row
            ready = [sid for sid, sd in foes[by] if (sk is None or sid == sk) and can_stop(sd, sd_c) and _far(F.dist(by, a, t)) <= intr_range(F, by, sd, t) and _ready(F, by, sid, sd, t)]
            if not ready: continue
            tm = m.team(a)
            out.append({"t": round(t, 1), "id": a, "tm": tm, "team": m.tag[tm], "who": m.roles[a], "skill": F.sname(c[1]), "monk": a in E.monk, "fault": False,
                        "on": m.roles[c[5]] if c[5] in m.PL and c[5] != a else None, "on_id": c[5] if c[5] in m.PL and c[5] != a else None, "by": [F.name(by), F.sname(ready[0])]})
    return sorted(out, key=lambda r: r["t"])


def caught_by_player(CT):
    """R-789: the casts caught by a ready interrupt over the whole match, by player (non-monks too): context for the report, never a fault of its own.
    [{team, who, monk, n, at_deaths, skills: {skill: count}}], the most caught first."""
    by = collections.OrderedDict()
    for c in CT:
        r = by.setdefault(c["id"], {"team": c["team"], "who": c["who"], "monk": c["monk"], "n": 0, "at_deaths": 0, "skills": collections.Counter()})
        r["n"] += 1; r["at_deaths"] += bool(c["fault"]); r["skills"][c["skill"].replace(" PvP", "")] += 1
    return sorted(({**r, "skills": dict(r["skills"].most_common())} for r in by.values()), key=lambda r: (-r["n"], r["team"], r["who"]))


def say_caught(c, plain=False):
    """A cast into a ready interrupt in a sentence; `plain`: the wording of a death's row, with no ruling numbers (R-820; his mark of Men v NwAy, 4:35)."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    nm = lambda s_: s_.replace(" PvP", "")
    return (f"{clk(c['t'])} {c['team']}'s {c['who']} cast {nm(c['skill'])}" + (f" on {c['on']}" if c.get("on") else "") + f" into a ready interrupt and was interrupted: {c['by'][0]} had "
            + f"{nm(c['by'][1])} ready and in range when the cast began" + ("." if plain else " (R-743" + ("; inside the kill attempt of a death, so a fault, R-789)." if c.get("fault") else "; context, no fault away from a death, R-789).")))


# ------------------------------------------------------------------ the faults said on a death and on a play (stage X4; R-713, R-714, R-715)
FAULT_KINDS = ("prot", "heal", "interrupt")      # the kinds of missed chance stage X3 passed on unseen matches (`cases.py attempts` section G, which stops with an error
                                                 # when its verdicts and this line differ): a strip missed by the attack reads backwards and pressure on the target's
                                                 # monks shows no difference, so neither is ever told as a fault (R-285). All three are the defence's, so by R-714 a
                                                 # fault is listed only where a player died: on a spike that killed, and in the death accounts.


FAULT_BY_RULING = ("interrupt",)   # R-805: the interrupt on a spike skill is a fault on a spike (400 or more inside 3 s), never on a burst on a hurt player, by his ruling:
                                   # the check on unseen matches is read on the spikes alone and stands beside it (`cases.py attempts`, section G), and where it
                                   # fails there it is brought to him (R-744) without stopping the report


RULED_KINDS = ("strip", "let through")
                            # the kinds of missed chance he rules by name (R-744): told as faults whatever the check on unseen matches shows, the check's result said beside
                            # them (`ruled_check`), and brought to him where they read backwards. A strip ready and not used on a protted target is the attack's, so by
                            # R-714 it is listed on a spike that failed (R-729). A prot or heal let through with an interrupt ready is the attack's too (R-850,
                            # "built now and kept by name"; on a spike only). Pressure on the target's monks is ruled by nobody and fails the check: never told.


def strip_effective(r):
    """His definition of a strip that matters (R-835, amended by R-839 and R-840): a strip counts by what it took, whether or not it deals damage.
    On a spike: it takes a prot off the target before the first big hit, or a prot or a heal off him during the spike (R-839: "a non-damaging strip
    should definitely be counted"; it read strongest, +14.5 points killed in 9 groups of 10). On a burst on a hurt player, which runs a little longer:
    it takes a prot or a heal (Patient Spirit) off him before or during it. A strip that deals damage (STRIP_HITS: Shatter Enchantment and its like)
    and takes neither a prot nor a heal is no strip in this measure (R-840: "still good for damage, but it should just be counted like any other
    damage spell"): its damage is in the spike's own sum. Claude's readings, his to correct: before = in the ATT_BEFORE_S before the first big hit;
    during = from the first big hit to SPIKE_S after it; a prot or a heal = `forensics.is_prot`, `is_heal` on the enchantment taken. A record older
    than the strip's rows reads as it did."""
    rows = r["strip"].get("rows")
    if rows is None: return bool(r["prots_up"]) and any(prot and a <= CHANCE_S for a, prot in r["strip"].get("at", []))
    if r.get("hurt") is not None: return any(lead <= SPIKE_S and (prot or heal) for lead, _e, _s, prot, heal, _hits in rows)
    return any((prot and lead < 0) or ((prot or heal) and 0 <= lead <= SPIKE_S) for lead, _e, _s, prot, heal, _hits in rows)


def chance_tests():
    """Each kind of missed chance as (taken, missed, late), each a test on a kill attempt, all read over the same seconds (from 3 s before the first big hit to
    CHANCE_S after it, the seconds a monk's chance is looked for): a spike that kills ends at the death and one that fails is read for 8 s, so anything counted
    to the end of the attempt piles up on the spikes that failed. Taken by anyone in time is taken (R-715), where the cast landed (R-797: it finished, and
    before he died; the record's `prots_cast` and `heals_cast` say how each ended). Late: done, but only after those seconds (out of
    time, R-713). The one reading of taken and missed: stage X3's test (`cases.py`) and the faults listed (`deaths`) both use it."""
    CH = CHANCE_S
    ints = lambda r: [x for x in r["missed"] if x["kind"] == "interrupt" and x.get("at", 0) <= CH] if r.get("hurt") is None else []      # R-805: on a spike only; a burst on a hurt player has no spike skill to interrupt
    out = {}
    for kind, key in (("prot", "prots_cast"), ("heal", "heals_cast")):
        tk = (lambda key: lambda r: any(d <= CH and o == "finished" for _, d, o in r[key]))(key)      # R-797: taken only where it landed
        has = (lambda kind: lambda r: any(x["kind"] == kind and x.get("chance") for x in r["missed"]))(kind)
        out[kind] = (tk, (lambda tk, has: lambda r: has(r) and not tk(r))(tk, has), lambda r: False)
    mi = lambda r: any(x.get("chance") for x in ints(r))
    out["interrupt"] = (lambda r: any(x.get("taken") for x in ints(r)) and not mi(r), mi, lambda r: False)
    st = strip_effective                                  # R-835: by what the strip took and when (replaces a prot stripped by CHANCE_S with a prot still on him at the first big hit)
    out["strip"] = (st, lambda r: not st(r) and any(x["kind"] == "strip" and x.get("chance") for x in r["missed"]),
                    lambda r: r["strip"]["n"] > 0 and not st(r))
    pt = lambda r: any(a <= CH for a in r["pressure"].get("interrupts_at", []))
    out["pressure"] = (pt, lambda r: not pt(r) and any(x["kind"] == "pressure" and x.get("chance") for x in r["missed"]),
                       lambda r: r["pressure"]["interrupts"] > 0 and not pt(r))
    # R-850: a prot or heal for the target let through with an interrupt ready, on a spike only. Taken is the attack's good play of R-836, a prot or heal
    # for him that the attack stopped in those seconds (`good`), with none let through; missed, one that landed with an interrupt ready (or thrown and
    # missed). Both have a monk casting for him: an interrupt can only land on a monk who casts
    lets = lambda r: [x for x in r["missed"] if x["kind"] == "let through" and x.get("chance") and x.get("at", 0) <= CH] if r.get("hurt") is None else []
    out["let through"] = (lambda r: r.get("hurt") is None and any(g[4] <= CH for g in r.get("good") or ()) and not lets(r), lambda r: bool(lets(r)), lambda r: False)
    return out


def deaths(E, atts, prs=None, trig=None):
    """Every death of a player with the checked chances his team missed (stage X4; kept beside the plays as `flag_cost[rid].deaths`, no play reads it). A fault
    is a missed chance of a kind stage X3 passed (FAULT_KINDS), none priced or ranked (R-713), and all are the defence's, so they are listed where a player
    died (R-714): on the spike that killed him, read from its kill attempt (a prot, a heal, an interrupt on a spike skill), and on a death with no spike
    (under 400 on him inside 3 s) from the pressure attempt that killed him (R-749: `pressure`, in place of the heaviest 2 s on him; a prot, a heal; the
    interrupt chance is defined on a spike's skills). Where he died without having been kept in danger (`kept` False: he fell from above the line and died
    inside a second, or with too little landing on him) the reading starts at the first thing the enemy landed on him after the replay last found him above
    the line (`Forensics.death_start`). Each death carries the sum (`ledger`, R-734) and each fault what it would have stopped or added (`_amounts`).
    R-828 (amending R-715, on the Mesmer of RACK v hdm at 6:15: "could prot not have saved him here? He had SB and LS and no shame or knockdown"; "Go with B"):
    a prot or heal a team mate landed did not save a player who died, so it excuses no other monk: every monk who landed none of that kind on him is read
    for his own chance, and listed where his cast alone would have saved him (R-812, `death_rulings`); `taken` still records what landed. A monk whose
    cast came too late (R-802) is listed with what else of that kind he had ready at his earlier moment (`began`: the one he began; `also_ready`). R-715
    stands where the player lived (the kill attempts' own records and their checks are untouched). Deep Wound left on him: each monk's removal with what it would have done (`removal_saves`). A monk's prot or
    heal on him lost to Shame inside the kill attempt (`shamed`: places in `trig`, the match's trigger rows). The record holds what was there; its words are `say_death`. Beside the faults, what was no chance: a monk busy on a player under pressure (R-711) or out of energy (R-681). The deaths recorded as
    the match ends are none (`Moments.over`)."""
    from forensics import is_prot, is_heal
    F, m, T = E.F, E.m, chance_tests()
    F.casts()
    pl, out = set(m.PL), []
    names = sorted((F.name(a) for a in pl), key=len, reverse=True)
    who_what = lambda s_: next(([n, s_[len(n) + 1:]] for n in names if s_.startswith(n + " ")), [s_, ""])      # "tag role skill" as [player, skill]: the attempt record keeps one string
    for e in F.ev:
        if e[1] != "dt" or e[2] not in pl: continue                # not a death, or an NPC's: no player's death to account for
        a = e[2]
        if e[0] is None: raise ValueError(f"deaths: {m.roles.get(a, a)} has a death with no time in the replay; it would vanish from deaths, execution and facts (R-460)")
        td, tm = e[0] / 10, m.team(a)
        if tm not in (1, 2): raise ValueError(f"deaths: {m.roles.get(a, a)} dies at {td:.1f} s on team {tm!r}, neither of the two; the death would vanish (R-460)")
        if td >= E.M.over: continue                                # the losing team recorded dying all at once as the match ends is no death to account for (Moments.over)
        r = max((r for r in atts if r["killed"] and r["tm"] == 3 - tm and r["target"] == m.roles[a] and abs(r["t"] + r["s"] - td) <= 0.3), key=lambda r: r["t"], default=None)
        d = {"t": round(td, 1), "id": a, "tm": tm, "team": m.tag[tm], "who": m.roles[a], "by": m.tag[3 - tm], "spike": r is not None}
        faults, taken, begun, q = [], [], [], None
        if r is not None:
            d.update(first=r["t"], dmg=r["dmg"], attackers=r["attackers"], spread=r["spread"])
            d["ledger"] = r.get("ledger")
            for kind in ("prot", "heal"):
                if kind not in FAULT_KINDS: continue
                tk, mi, _ = T[kind]
                if tk(r): taken.append(kind)
                # R-828 (amending R-715): he died, so a cast of this kind a team mate landed excuses no other monk: each is read for his own chance
                faults += [{"kind": kind, "by": x["by"], "id": x.get("id"), "skills": list(x["skills"]), "at": x["at"], "energy": x.get("energy"), "amounts": dict(x.get("amounts") or {}), **{k_: x[k_] for k_ in ("self", "too_late") if k_ in x}} for x in r["missed"] if x["kind"] == kind and x.get("chance")]
                key_ = {"prot": "prots", "heal": "heals"}[kind]
                begun += [[kind, n_, d_, o_, by_] for (n_, d_, o_), by_ in zip(r[key_ + "_cast"], r[key_ + "_by"]) if o_ != "finished"]
            if "interrupt" in FAULT_KINDS and r.get("hurt") is None:       # R-805: a fault on a spike only, never on a burst on a hurt player
                for x in r["missed"]:
                    if x["kind"] != "interrupt" or x.get("at", 0) > CHANCE_S: continue
                    if x.get("taken"): taken.append("interrupt")
                    elif x.get("chance"): faults.append({"kind": "interrupt", "skill": x["skill"], "by": [who_what(b_) for b_ in x["by"]], "at": x["at"], "amount": x.get("amount"), **({"tried": x["tried"]} if x.get("tried") else {})})
            other = [x for x in r["missed"] if x.get("busy_on") or x.get("out_of_energy") or x.get("spiked") or x.get("pressed") or x.get("barred") or x.get("disabled") or x.get("no_time")]
            d["interrupted"] = [who_what(x["by"][0]) + [x["skill"]] for x in r["missed"] if x["kind"] == "interrupt" and x.get("taken") and x.get("by") and x.get("at", 0) <= CHANCE_S and r["t"] + x.get("done", 0) <= td + .05] if r.get("hurt") is None else []
            d["spike_casts"] = r.get("spike_casts") or {}
        else:
            # R-749: the pressure attempt that ended in this death, in place of the heaviest 2 s on him; where he was not kept in danger, from the first
            # thing landed on him after he was last found above the line (`Forensics.death_start`). One reading of where it starts for both.
            q = next((q for q in (prs or ()) if q["killed"] and q["id"] == a and abs(q["t"] + q["s"] - td) <= 0.3), None)
            bt, kept = (q["t"], True) if q is not None else F.death_start(a, td)
            tk_, rows_ = F.taken(a, bt - .05, td)
            d.update(first=round(bt, 1), kept=bool(kept), dmg=round(sum(tk_.values())), attackers=sorted({m.roles[x[3]] for x in rows_ if x[3] in pl}),
                     ledger=q["ledger"] if q is not None else ledger(E, a, bt, td, True))
            kinds = {k: f for k, f in (("prot", is_prot), ("heal", is_heal)) if k in FAULT_KINDS}
            ch = [_amounts(E, c, (a, bt, True, d["ledger"])) for c in F.chances(a, bt, td, kinds, died=True)]
            taken = F.taken_in_time(a, bt, kinds, td)
            begun = F.begun(a, bt, kinds, td)
            faults = [{"kind": c["kind"], "by": c["by"], "id": c.get("id"), "skills": list(c["skills"]), "at": c["at"], "energy": c.get("energy"), "amounts": dict(c.get("amounts") or {}), **{k_: c[k_] for k_ in ("self", "too_late") if k_ in c}} for c in ch if c["chance"]]      # R-828, as on a spike
            other = [c for c in ch if c.get("busy_on") or c.get("out_of_energy") or c.get("spiked") or c.get("pressed") or c.get("barred") or c.get("disabled") or c.get("no_time")]
        # R-783: a death with nothing landed on him in the record lists no fault (the record does not show what killed him); and a pact kill (he died as
        # the player he had resurrected with Death Pact Signet died: the signet kills its caster) is a why of its own: no chance of his team's is read on it
        pk = F.pact_kill(a, td)
        if pk is not None: d["pact"] = {"by": m.roles[pk[0]], "id": pk[0], "cast": round(pk[1], 1)}
        rs_ = raised(E, a, td)
        if rs_ is not None: d["raised"] = rs_
        d["after"] = death_after(E, a, td, rs_)                # step 13b: what became of the death (raised, the base res, the end; the resurrections stopped on him)
        # the walk of the sum, as `saves`, `prot_would` and `interrupt_saves` read it (not floored at nought): where it ends, and whether its parts reach
        # nought well before the second he died. Kept on the record so that a line says why a save is not told from the record itself; it was told from
        # the other reason being absent (the readability test of 2026-11-29, night)
        if (d.get("ledger") or {}).get("start") is not None:
            hp_, _lo, early_ = _sum_walk(E, a, d["ledger"], _sum_events(E, a, d["ledger"], True))
            d["walk"] = {"ends": round(hp_), "early": bool(early_), "over": bool(hp_ > WOULD_BALANCE)}      # `over`: before rounding (a walk that ends at 60.4 is not told: BcS's 7 Monk, 2c764dac 11:16)
        if r is None and not d["dmg"] and not (d.get("ledger") or {}).get("landed"): d["nothing_landed"] = True
        if d.get("pact") or d.get("nothing_landed"): faults, taken, other, begun = [], [], [], []; d.pop("interrupted", None)
        if r is not None: d["hurt"] = r.get("hurt")
        src = r if r is not None else q                      # stage 3: what the attempt that killed him shows of his own play, and Deep Wound left on him (R-725)
        if src is not None and not d.get("pact"):
            d["stance"], d["walked"] = src.get("stance") or [], src.get("walked") or []
            faults += [{"kind": "deep wound", "by": x["by"], "id": x.get("id"), "skills": list(x["skills"]), "at": x["at"], "energy": x.get("energy"), "gives": x.get("gives")} for x in src["missed"] if x["kind"] == "deep wound" and x.get("chance")]
            if r is not None: d["into"], d["deep_wound"] = r.get("into"), r.get("deep_wound")
            if src.get("dw") == "left": d["dw_left"] = [dict(x) for x in src.get("dw_why") or ()]      # Deep Wound still on him as he died: why each monk with no chance had none
            d["place"], d["followed"], d["crits_moving"] = src.get("place"), src.get("followed"), src.get("crits_moving")      # stage 5: where he stood, whom he followed, his own play (the attack's snared frontline is no why of a death)
        elif not d.get("pact") and not d.get("nothing_landed"):      # no attempt of its own (not kept in danger first): his place at the start of what killed him
            pa = place_at(E, a, d["first"])
            d["place"], d["followed"] = (None if pa is None else {k_: v_ for k_, v_ in pa.items() if not k_.startswith("_")}), followed(E, a, pa)
        # R-789, R-793: a backline monk's cast caught inside the kill attempt that killed this player (from ATT_BEFORE_S before its start to the death),
        # his own or one for him, is a fault, listed on the death; every other cast caught is context
        d["caught"] = []
        if not d.get("pact") and not d.get("nothing_landed"):
            for i, c in enumerate(E.caught()):
                if c["monk"] and c["tm"] == tm and (c["id"] == a or c.get("on_id") == a) and d["first"] - ATT_BEFORE_S <= c["t"] <= td: c["fault"] = True; d["caught"].append(dict(c, place=i))
        d["faults"] = faults
        d["taken"] = sorted(set(taken))
        d["begun"] = sorted(begun, key=lambda b_: (b_[2], b_[1]))        # R-797: a prot or heal begun on him in time that never landed: not taken, said as context
        why_ = lambda x: ({"busy_on": x["busy_on"]} if x.get("busy_on") else {"spiked": True} if x.get("spiked") else {"pressed": True} if x.get("pressed")
                          else {"barred": x["barred"], "skills": x["skills"]} if x.get("barred") else {"disabled": x["disabled"], "skills": x["skills"]} if x.get("disabled")
                          else {"no_time": x["no_time"], "skills": x["skills"]} if x.get("no_time") else {"out_of_energy": True})
        d["no_chance"] = [{"kind": x["kind"], "by": x["by"], **why_(x)} for x in other if x["kind"] in FAULT_KINDS]
        # the match report's readings (R-810): the damage from the first big hit to the death, the set he held, Shadow Shroud on him, what stopped his monks at
        # the spike itself, what did land for him; and beside each missed prot, heal and interrupt whether it would have saved him and by when (`saves`)
        if not d.get("pact") and not d.get("nothing_landed"):
            d["span"] = {"dmg": round(sum(F.taken(a, d["first"] - .05, td)[0].values())), "s": round(td - d["first"], 1)}
            if src is not None:
                d["set"], d["shroud"], d["monks"], d["landed"] = (dict(src["set"]) if src.get("set") else None), src.get("shroud"), src.get("monks") or [], src.get("landed") or []
                d["shroud_by"] = src.get("shroud_by")
                if src.get("good"): d["good"] = src["good"]      # R-836: from the spike that killed him, or from the pressure attempt
            else:                                              # no attempt of its own (he was not kept in danger first): read here, the same way
                on_a = [c for h in F.players(tm) for c in F._by_agent.get(h, ()) if F.cast_on(c, a) and d["first"] - ATT_BEFORE_S <= c[2] <= td]
                d["set"], d["shroud"] = target_set(E, a, d["first"]), shroud_on(E, a, d["first"], min(td, d["first"] + CHANCE_S))
                d["shroud_by"] = shroud_by(E, a, d["first"], min(td, d["first"] + CHANCE_S))
                d["monks"], d["landed"] = monks_at(E, [h for h in F.players(tm) if h in E.monk], a, d["first"], td), landed_casts(E, on_a, a, d["first"], td, True)
                g_ = monks_stopped(E, F.players(3 - tm), [c for c in on_a if is_prot(F.sdata(c[1])) or is_heal(F.sdata(c[1]))], d["first"], td - d["first"])
                if g_: d["good"] = g_
            for x in faults:
                if x["kind"] in ("prot", "heal") and x.get("id") is not None:
                    if "too_late" in x:                    # the cast he began too late, and what else of that kind he had ready at his earlier moment (R-828)
                        x["began"] = x["skills"][0]
                        for nm_ in also_ready(E, x["id"], a, {"prot": is_prot, "heal": is_heal}[x["kind"]], d["first"] + x["at"], td, x["skills"]):
                            x["skills"].append(nm_)
                            if x["kind"] == "prot":
                                w_ = prot_would(E, x["id"], nm_, a, d["first"] + x["at"], True, d.get("ledger"))
                                x["amounts"][nm_] = None if w_ is None else w_
                    x["save"] = saves(E, x, a, d["first"], td, d.get("ledger"))
                elif x["kind"] == "interrupt": x["saves"] = interrupt_saves(E, a, d.get("ledger"), (x.get("amount") or {}).get("damage"))
                elif x["kind"] == "deep wound": x["save"] = removal_saves(E, x, a, d["first"], td, d.get("ledger"))
            # a monk's prot or heal on him lost to Shame inside the kill attempt (R-739; the trigger rows): said on this death
            d["shamed"] = [i for i, x in enumerate(trig or ()) if x["kind"] == "shame" and x["tm"] == tm and x.get("on_id") == a and d["first"] - ATT_BEFORE_S <= x["t"] <= td + .05]
            death_rulings(E, d, a, tm, td, r)
        out.append(d)
    for d in out:                                          # on the death of the player a pact was made on: whose death his own brought
        if d.get("pact"):
            c = next((x for x in out if x["id"] == d["pact"]["id"] and abs(x["t"] - d["t"]) <= .2), None)
            if c is not None: c.setdefault("took", []).append(d["who"])
    for h in trebuchet_hits(E):                           # R-1137: a death whose recap holds a hit of the trebuchet carries it (read by nothing, R-496)
        if h["kind"] != "death": continue
        d = min((x for x in out if x["id"] == h["id"] and abs(x["t"] - h["t"]) <= 2), key=lambda x: abs(x["t"] - h["t"]), default=None)
        if d is not None: d["trebuchet"] = h
    return sorted(out, key=lambda d: d["t"])


def _back(E, a, td):
    """The second the replay next finds a alive after his death at td: the first sample that finds him alive after one that finds him dead. None where
    he stays dead to the end, or no sample finds him dead."""
    F = E.F
    ts = F._track(a)[0]
    dead = next((u for u in ts if u >= td - 1.05 and not F.alive(a, u)), None)
    return None if dead is None else next((u for u in ts if u > dead and F.alive(a, u)), None)


RES_CLOCK_OFF_S = 3         # the base res is off the stored clock's two-minute mark from this far (R-907): the match's base res is then read at its own second (`res_offset`). Also how far apart two returns may lie and still be one base res
RES_FOUND_S = -0.8          # where a return at the base res is found against the mark in a match whose clock is right: the middle of 7,723 such returns in 876 matches (2026-12-02; a sample finds him up to a second or so after, and the dead come back a little before the mark)


def res_offset(m):
    """R-907, round 2's step 12: the seconds by which this match's base res lies off the two-minute mark of its stored clock, taken from the match's own
    base res. His word: the stored clock of some matches runs apart from the game's two-minute clock, and an offset for those matches is what it needs.
    The dead who come back with no resurrection skill cast on them (`raised` None) while the match is still on (a player dead when the Lord dies is
    stood up with the end of the match: no base res) come back at the base res, all at one second of the two minutes. The match's base res is the
    largest set of such returns within RES_CLOCK_OFF_S of one of them, counted round the two minutes (of two sets of one size, the one nearer the mark). Where
    that set is two returns or more and its middle is within RES_CLOCK_OFF_S of where a return is found in a match whose clock is right (RES_FOUND_S),
    the base res is on the mark (`kind` "on", `off` 0). Off the mark, the offset is taken (`kind` "off"; `off` the middle less RES_FOUND_S, to the
    second) where the set is two returns or more, more than half of them, and no two players outside it came back together (a second base res at
    another point of the two minutes: the clock does not hold one base res, `kind` "no one clock", `off` 0 and the match named at the end of the
    run). One return alone, or none, proves nothing (an unrecorded resurrection looks the same): `off` 0.
    {off, kind, n, phase, away: the returns outside the set}. Every reading of the base res goes through it (`GameState.next_res`, `res_marks`,
    `res_phase`); `Match.res_clock()` holds it. Checked against gvg.report's own recorded length (R-707): notes 44 round 2, step 12."""
    import statistics, forensics
    from types import SimpleNamespace
    from common import RES_EVERY
    E = SimpleNamespace(F=forensics.Forensics((m.o.get("meta") or {}).get("id"), m), m=m)
    F, pl = E.F, set(m.PL)
    lords = {i for i, a in enumerate(m.A) if a.get("npc") == "guild_lord"}
    over = min((e[0] / 10 for e in F.ev if e[1] == "dt" and e[0] is not None and e[2] in lords), default=None)
    rel = lambda v: (v + RES_EVERY / 2) % RES_EVERY - RES_EVERY / 2          # a difference of two seconds of the two minutes, the short way round
    back = []
    for e in F.ev:
        if e[1] != "dt" or e[0] is None or e[2] not in pl: continue
        a, td = e[2], e[0] / 10
        u = _back(E, a, td)
        if u is None or (over is not None and u >= over) or raised(E, a, td) is not None: continue
        back.append((u, a))
    if not back: return {"off": 0, "kind": "no return", "n": 0, "phase": None, "away": 0}
    mid = lambda g: statistics.median(rel(x[0]) for x in g)
    best = max(([x for x in back if abs(rel(x[0] - c[0])) <= RES_CLOCK_OFF_S] for c in back), key=lambda g: (len(g), -abs(mid(g) - RES_FOUND_S)))
    out = [x for x in back if x not in best]
    ph = round(mid(best), 1)
    r = {"off": 0, "n": len(back), "phase": ph, "away": len(out)}
    if len(back) == 1: r["kind"] = "one return"
    elif len(best) >= 2 and abs(ph - RES_FOUND_S) < RES_CLOCK_OFF_S: r["kind"] = "on"
    elif len(best) < 2 or len(best) * 2 <= len(back) or any(x[1] != y[1] and abs(x[0] - y[0]) <= 1 for x in out for y in out): r["kind"] = "no one clock"
    else: r["kind"], r["off"] = "off", int(round(ph - RES_FOUND_S))
    return r


def res_clock(E):
    """R-907: where the base res falls on the match's stored clock, the record beside the plays (`res_offset`, which every reading of the base res
    goes through since round 2's step 12; `moments.py all` says the matches off the mark and those that hold no one base res at the end of a run)."""
    return dict(E.m.res_clock())


RAISED_LAG_S = 2            # a player brought back by a resurrection skill is found alive by his next sample, up to this long after the cast finished (his samples are about a second apart: 0 to 1.2 s on the development set)


def raised(E, a, td):
    """Was a, who died at td, brought back by a resurrection skill before the base res? The replays record no resurrection, so it is read from his own
    samples and the casts: the first sample that finds him alive after one that finds him dead, and a team mate's finished cast on him of a skill
    tagged as one that resurrects (`skill_tags.json`, `what`) which ended inside RAISED_LAG_S before that sample. {by, skill, at: the second the cast
    finished, after: seconds from his death}; None where he came back at the base res, stayed dead, or no such cast is in the record (on the
    development set 402 of 1,832 deaths: Death Pact Signet 177, Flesh of My Flesh 150, Resurrection Signet 52, Resurrect 15, Signet of Return 8)."""
    F, m = E.F, E.m
    F.casts()
    back = _back(E, a, td)
    if back is None: return None
    c = max((c for h in F.players(m.team(a)) if h != a for c in F._by_agent.get(h, ()) if c[5] == a and c[4] == "finished" and c[3] is not None and c[1] is not None
             and back - RAISED_LAG_S <= c[3] <= back + .3 and c[3] > td and ((tag_of(F, c[1]) or {}).get("what") or "").startswith("resurrect")), key=lambda c: c[3], default=None)
    return None if c is None else {"by": F.name(c[0]), "skill": F.sname(c[1]), "at": round(c[3], 1), "after": round(c[3] - td, 1)}


def death_after(E, a, td, rs=None):
    """Round 2's step 13b (the specification's 3.7, "what became of each death"): how the death of a at td ended, from his own samples, his team's
    casts and the match's base res (`Match.res_clock`, step 12's offset in place). {kind, dead_s, back, ...}:
    "raised": brought back by a resurrection skill (`raised`, passed in as `rs`; who, with what and how soon are `d["raised"]`, as before);
    "base res": the replay next finds him alive at a base res of the match's own clock (inside RES_CLOCK_OFF_S of where a return at the base res is
      found, RES_FOUND_S: step 12's own line); `res` is that base res, `missed` the base res that went by while he lay dead (he died as one went, or
      was not in the game to be stood up);
    "to the end": the replay never finds him alive again while the match is on (`dead_s` to the end of the match, `Moments.over`);
    "not recorded": he is found alive away from any base res with no resurrection skill finished on him in the record (a resurrection the replay
      did not keep): said as that and counted at the end of a run, never read as a base res (R-460).
    `dead_s`: the seconds he lay dead (to the cast that raised him, to the sample that finds him alive, or to the end). `stopped`: each resurrection
    skill a team mate began on him while he lay dead that did not finish: [{by, skill, t: the second it stopped, how: "interrupted" (`by_foe`,
    `with`: who stopped it and with what, where the record names them), "hit while Dazed" or "cancelled" (the caster's own: also a fake cast)}], in
    order. An interrupted one is the other team's good play; none is read as a fault. No play reads it."""
    from common import RES_EVERY
    F, m, M = E.F, E.m, E.M
    F.casts()
    back = _back(E, a, td)
    if back is not None and back >= M.over: back = None                  # stood up with the end of the match: no return
    end = (rs["at"] if rs else back) if (rs or back is not None) else M.over
    o = {"kind": None, "dead_s": round(end - td, 1), "back": None if back is None else round(back, 1)}
    if rs: o["kind"] = "raised"
    elif back is None: o["kind"] = "to the end"
    else:
        off = m.res_off
        res = off + RES_EVERY * round((back - RES_FOUND_S - off) / RES_EVERY)
        if abs(back - RES_FOUND_S - res) <= RES_CLOCK_OFF_S:
            o["kind"], o["res"] = "base res", int(res)
            o["missed"] = max(0, int(round((res - E.M.st.next_res(td)) / RES_EVERY)))
        else: o["kind"] = "not recorded"
    st_ = []
    for h in F.players(m.team(a)):
        if h == a: continue
        for c in F._by_agent.get(h, ()):
            if c[5] != a or c[1] is None or c[3] is None or c[4] == "finished" or not (td < c[2] <= end + .05): continue
            if not ((tag_of(F, c[1]) or {}).get("what") or "").startswith("resurrect"): continue
            x = {"by": F.name(h), "skill": F.sname(c[1]), "t": round(c[3], 1), "how": c[4]}
            if c[4] == "interrupted":
                w = F.stopped_by(c)
                if w is not None: x["by_foe"], x["with"] = m.roles[w[0]], w[1]            # the enemy player, by his role (his team is the death's `by`)
            st_.append(x)
    if st_: o["stopped"] = sorted(st_, key=lambda x: x["t"])
    return o


def say_after(d, clk=None, mine=None, nm=None):
    """A death's `after` in words (step 13b): one line, None where the record has none. A raised death keeps its own line (`death_lines`); here the
    resurrections stopped on him and, where no skill raised him, how long he lay dead and to what."""
    o = d.get("after")
    if not o: return None
    clk = clk or (lambda t: f"{int(t // 60)}:{int(t % 60):02d}")
    mine = mine or (lambda s_: s_); nm = nm or (lambda s_: s_)
    L = []
    if o["kind"] == "base res":
        L.append(f"he lay dead {o['dead_s']:g} s, to the base res at {clk(o['res'])}" + (f" ({o['missed']} base res went by while he lay dead)" if o.get("missed") else ""))
    elif o["kind"] == "to the end": L.append(f"he lay dead to the end of the match, {o['dead_s']:g} s")
    elif o["kind"] == "not recorded": L.append(f"he is found alive again {o['dead_s']:g} s later, at {clk(o['back'])}, away from the base res and with no resurrection in the record")
    S = o.get("stopped") or ()
    it = [x for x in S if x["how"] != "cancelled"]
    for x in it:
        L.append(f"{mine(x['by'])}'s {nm(x['skill'])} on him was " + ("interrupted" + (f" by {d['by']}'s {x['by_foe']} with {nm(x['with'])}" if x.get("by_foe") else "") if x["how"] == "interrupted" else "stopped by a hit while Dazed") + f" at {clk(x['t'])}")
    n = len(S) - len(it)
    if n: L.append(f"{n} resurrection{'s' if n > 1 else ''} begun on him {'were' if n > 1 else 'was'} cancelled by the caster")
    return None if not L else "Context: " + "; ".join(L) + "."


def also_ready(E, h, tgt, test, u, end, skip=()):
    """The other skills of a kind (`test` on the skill data) monk h could have cast on tgt at second u and landed before `end`: off recharge, not disabled, in
    reach, in time (Daze doubling a spell), no enchantment on a target under Shadow Shroud, no spell through Shame, nothing through Diversion; his hands
    are taken as free, as at the moment of the chance this is asked beside (`Forensics.chances`). Names, in bar order, without those in `skip`."""
    from forensics import can_self
    from common import CAST_R
    F, out = E.F, []
    if h != tgt and _far(F.dist(h, tgt, u)) > CAST_R: return out
    dz = 2 if F.dazed_at(h, u) else 1
    for sid in (E.m.A[h].get("bar") or []):
        sd = F.sdata(sid) if sid else {}
        ty = sd.get("type") or ""
        if not sid or not test(sd) or F.sname(sid) in skip or (h == tgt and not can_self(sd)): continue
        if u + cast_s(sd) * (dz if "Spell" in ty else 1) > end + 1e-6 or not F.ready(h, sid, sd, u, hands=False): continue
        if ("Enchantment" in ty and F.barred(tgt, "enchant", u)) or F.barred(h, "skill", u) or ("Spell" in ty and F.barred(h, "ally spell", u)): continue
        out.append(F.sname(sid))
    return out


SHOWN_PER_MONK = 2          # R-817: no more than two skills of one kind are listed for one monk ("no more than the first 2 from the same monk"): the two that give the most
HURT_LOOK_S = 10            # how a hurt player came to be hurt is looked for this long before the burst's first big hit (Claude's draft)
AREA_LAG_S = 1.2            # a cast aimed at another player reaches him this long after it finished at most: the record sets the hits of one cast on its
                            # other targets half a second apart (Invoke Lightning on the Paragon at 1:57.7, the Warrior at 1:58.2, the Ranger at 1:58.7 in 51683de9)


def hurt_before(E, a, first):
    """R-818: how a hurt player came to be hurt before the burst that killed him: the hits on him in the HURT_LOOK_S before its first big hit that came from
    a cast aimed at another player of his team (the cast's skill reaches adjacent or nearby foes or foes in the area, by its tags; the hit lands inside
    AREA_LAG_S of the cast finishing; not an attack, not a cast on him). [{skill, on (the player it was cast on), n, amount, from, to (seconds before)}]."""
    F, m, out = E.F, E.m, collections.OrderedDict()
    wide = lambda sid: any(k in ("adjacent", "nearby", "in the area") for k in ((tag_of(F, sid) or {}).get("area") or ()))
    for x in F.hits_on(a):
        if not (first - HURT_LOOK_S <= x[0] < first - 1e-6) or x[2] not in m.PL or x[3] == "attack" or x[4]: continue
        c = max((c for c in F._by_agent.get(x[2], ()) if c[4] == "finished" and c[3] is not None and c[1] is not None and c[5] != a and c[5] in m.PL and m.team(c[5]) == m.team(a)
                 and x[0] - AREA_LAG_S <= c[3] <= x[0] + .05 and wide(c[1])), key=lambda c: c[3], default=None)
        if c is None: continue
        o = out.setdefault((tname(F, c[1]), c[5]), {"skill": tname(F, c[1]), "on": m.roles[c[5]], "n": 0, "amount": 0.0, "at": []})
        o["n"] += 1; o["amount"] += x[1]; o["at"].append(round(first - x[0], 1))
    return [{"skill": o["skill"], "on": o["on"], "n": o["n"], "amount": round(o["amount"]), "from": max(o["at"]), "to": min(o["at"])} for o in out.values()]


DEATH_Y_S = 20              # R-985: Time Y of a death, the death's own 20 s; NPC damage at a death is also read over it (round 8, item A4)


def npc_over_death(E, a, td):
    """Round 8, item A4 (R-985): what the enemy landed on a over the death's own DEATH_Y_S up to his death, by their players and by their NPCs (`Forensics.taken`,
    the reading the sum's ledger uses, degen left apart as the ledger keeps it). Kept beside the ledger, whose window runs from the start of the damage: the
    death says both. {"from", "npc", "players"}."""
    tk, _ = E.F.taken(a, td - DEATH_Y_S, td)
    return {"from": round(max(0.0, td - DEATH_Y_S), 1), "npc": round(tk["npc"]), "players": round(tk["hit"])}


def reach_at_hit(E, a, monks, first, td):
    """Round 8, item A5: of the monks in reach (`Forensics.in_reach`: within CAST_R at any tenth from the first big hit to the death), those who were out of
    range at the first big hit, each with his distance then (None where he has no position) and the seconds after the hit at which he was first in range.
    A monk in reach who is never found in range here is a fault of the reading and stops the run (R-460). [{"who", "at_hit", "in_from_s"}]."""
    from common import CAST_R
    F, m, out = E.F, E.m, []
    for h in monks:
        d0 = _far(F.dist(h, a, first))
        if F.alive(h, first) and d0 <= CAST_R: continue
        u, back = first, None
        while u <= td + 1e-6:
            if F.alive(h, u) and _far(F.dist(h, a, u)) <= CAST_R: back = round(u - first, 1); break
            u += .1
        if back is None: raise RuntimeError(f"reach_at_hit: {m.roles[h]} is in reach of {m.roles[a]} ({first} to {td}) but never in range (R-460)")
        out.append({"who": m.roles[h], "at_hit": None if d0 >= 1e9 else int(round(d0, -1)), "in_from_s": back})
    return out


NO_MONK_LOOK_S = 10         # round 8, Job 4 (fa40-read-1 section 5, R-1122): how far before the first big hit a monk's having been in range is looked for, and
                            # the nearest monk's doing read (from this far before the first big hit to the death): the 10 s of measurement B's item 9 and the trace
MOVED_NONE = 100            # the trace's own reading of who moved (r8-traces section 4, the count R-1122 cites; Claude's, his to overrule): the gap's growth along the
MOVED_SHARE = 2 / 3         # line between them under 100 is "neither"; the monk's or the victim's part two thirds or more of it is his, else "both"
STILL_PATH = 300            # measurement B's item 9 (Claude's, his to overrule): a monk who walked less than this in the window and cast nothing "stood still"


def no_monk_facts(E, a, h, tm, first, td):
    """Round 8, Job 4 (fa40-read-1 section 5; R-1122: measured and stated, never judged): the facts at a death with no backline monk in range.
    Stated: "where" (the victim's place against his team at the first big hit: in the main team, or the away reason of `situation.away_at`, R-335; the
    group he stands in, `situation.groups_at`, with its numbers [his side, theirs] and place); "monk" (the nearest backline monk h, alive at the first big
    hit: his distance then and what he was doing from NO_MONK_LOOK_S before it to the death, measurement B's item 9: on a flag, on an NPC, keeping a team
    mate alive in another fight, casting in the victim's fight (on him, a team mate near him or an enemy), casting only on himself, moving and casting nothing, standing still); "before" (whether h was in range of the victim at
    any tenth of the NO_MONK_LOOK_S before the first big hit, and if so from when and who moved out: each one's step along the line between them, the
    trace's reading). Stored, read by no play: "alive" (each team's living players over the map, [his, theirs]) and "flags" (each team's flag carried, by whom,
    and who holds the stand). Rounded to the reading second of the first big hit where a second is needed."""
    import math, situation as SI
    from common import CAST_R
    F, m, M = E.F, E.m, E.M
    s, foe = int(first), 3 - tm
    aw = SI.away_at(M, s).get(a)
    g = next((g for g in SI.groups_at(M, s) if a in g["ids"][tm]), None)
    where = {"why": "main team" if aw is None else aw["why"], "phase": (aw or {}).get("phase"),
             "group": None if g is None else [len(g["ids"][tm]), len(g["ids"][foe])], "place": None if g is None else g["place"]}
    if g is not None and not isinstance(where["place"], str): where["place"] = M.place_words(*g["place"]) if isinstance(g["place"], (list, tuple)) else str(g["place"])
    alive = [sum(1 for b in M.st.players[k] if M.AL[b][s]) for k in (tm, foe)]
    car = set(M.st.carrier(s))
    own, since = M.st.stand_owner(s)
    flags = {"own_carried_by": next((m.roles[b] for b in car if m.team(b) == tm), None), "their_carried_by": next((m.roles[b] for b in car if m.team(b) == foe), None),
             "stand": None if own is None else m.tag[own]}
    out = {"where": where, "alive": alive, "flags": flags, "monk": None, "before": None}
    if h is None: return out
    pos = lambda z, u: (lambda q: None if not q else (q["x"], q["y"]))(m.snap(z, u))
    T1, Ts = int(round(first * 10)), int(round(td * 10))
    T0 = T1 - NO_MONK_LOOK_S * 10
    # what he was doing, from NO_MONK_LOOK_S before the first big hit to the death (item 9's reading)
    kinds = collections.Counter()
    for e in F.ev:
        if e[0] is None or e[0] < T0 or e[0] > Ts or e[2] != h or e[1] not in ("cs", "hl"): continue
        b = e[3]
        if b is None or b == h: k = "self"
        elif b == a: k = "victim"
        elif b in m.PL:
            dv = m.dist(b, a, e[0])
            k = "enemy" if m.team(b) != tm else ("mate here" if dv is not None and dv <= CAST_R else "mate elsewhere")
        else: k = "npc"
        kinds[(e[1], k)] += 1
    path, prev = 0.0, None
    for u in range(T0, Ts + 1, 10):
        q = pos(h, u)
        if q and prev: path += math.dist(q, prev)
        if q: prev = q
    casts = sum(v for (c, _), v in kinds.items() if c == "cs")
    carrying = any(c["a"] == h and c["s"] <= td and c["e"] >= first - NO_MONK_LOOK_S for c in M.st.carries)      # seconds (`GameState.carries`)
    doing = ("on an NPC" if kinds[("cs", "npc")] or kinds[("hl", "npc")] else "keeping a team mate alive in another fight" if kinds[("cs", "mate elsewhere")]
             else "carrying a flag" if carrying else "standing still, casting nothing" if not casts and path < STILL_PATH else "moving, casting nothing" if not casts
             else "casting only on himself" if not any(v for (c, k), v in kinds.items() if c == "cs" and k != "self") else "casting in the victim's fight")
    d0 = _far(F.dist(h, a, first))
    out["monk"] = {"who": m.roles[h], "at_hit": None if d0 >= 1e9 else int(round(d0, -1)), "doing": doing, "walked": round(path),
                   "casts": {f"{c} {k}": v for (c, k), v in sorted(kinds.items())}}
    last = None
    for u in range(T0, T1 + 1):
        p_, q_ = pos(h, u), pos(a, u)
        if p_ and q_ and math.dist(p_, q_) <= CAST_R: last = u
    if last is None: out["before"] = {"in_range": False}; return out
    P0h, P0a, P1h, P1a = pos(h, last), pos(a, last), pos(h, T1), pos(a, T1)
    if None in (P0h, P0a, P1h, P1a): out["before"] = {"in_range": True, "s_before": round((T1 - last) / 10, 1), "moved": None, "not_read": "a position is missing"}; return out
    d_0 = math.dist(P0h, P0a)
    ux, uy = (P0h[0] - P0a[0]) / max(d_0, 1), (P0h[1] - P0a[1]) / max(d_0, 1)
    ma = max((P1h[0] - P0h[0]) * ux + (P1h[1] - P0h[1]) * uy, 0)
    va = max(-((P1a[0] - P0a[0]) * ux + (P1a[1] - P0a[1]) * uy), 0)
    sm = ma + va
    moved = "neither" if sm < MOVED_NONE else "the monk" if ma >= MOVED_SHARE * sm else "the victim" if va >= MOVED_SHARE * sm else "both"
    out["before"] = {"in_range": True, "s_before": round((T1 - last) / 10, 1), "moved": moved, "monk_away": round(ma), "victim_away": round(va)}
    return out


NEAREST_LOOK_S = 10         # round 9, R9-2 (step M's third print, fa57-read-1 section 8): the nearest monk is read over the ten seconds before the death
NEAREST_GAP = 300           # step M's (measurement B's 300): the gap from -10 s to the death closing or opening by more than this, else steady; and
                            # the change shared out by each one's step along the line between them (MOVED_SHARE of it his), under this "steady"
NEAREST_HELD_S = 2          # step M's: knocked down, or crippled, for this many seconds of the window or more
NEAREST_CRIP_CAP_S = 10     # step M's: a cripple runs to its logged removal or this long after it (the replay logs no removal on a refresh or a death)
NEAREST_HEX_S = 18          # step M's: a movement-slowing hex landed on him in this many seconds before the death
NEAREST_LABELS = ("dead in the window", "carrying a flag", "knocked down", "snared", "casting on an NPC of his team", "casting on a team mate elsewhere",
                  "casting near the victim or on himself", "casting on an enemy or with no target", "moving with no cast", "standing with no cast")
_SLOWING = None


def _slowing_hexes():
    """Step M's slowing hexes: every hex whose wiki text slows movement ("slower" and "mov" in its description), by name with "(PvP)" taken off."""
    global _SLOWING
    if _SLOWING is None:
        import json, forensics
        o = json.load(open(forensics.SKILLS, encoding="utf8")); L = o if isinstance(o, list) else o.get("skills", o)
        _SLOWING = {s["name"].replace(" (PvP)", "") for s in L if "Hex" in (s.get("type") or "") and "slower" in (s.get("desc") or "").lower()
                    and "mov" in (s.get("desc") or "").lower()}
    return _SLOWING


def nearest_did(E, a, h, tm, first, td, facts):
    """Round 9, R9-2 (fa57-read-1 section 8; step M's third print, its table unchanged; R-1122: measured, never judged; R-815: range and speed first): on a
    death with no backline monk in reach, what the nearest backline monk h was doing over the NEAREST_LOOK_S before the death. Stored, no fault word:
    `label`, one of NEAREST_LABELS in that fixed order (dead at any second; carrying a flag; knocked down NEAREST_HELD_S or more; snared: crippled
    NEAREST_HELD_S or more or a slowing hex landed in the NEAREST_HEX_S before the death; then by his casts started, by their target: an NPC of his team,
    a team mate further than CAST_R from the victim, the victim or a team mate near him or himself, an enemy or no target; else moving (walked
    NEAREST_GAP or more) or standing, with no cast); `gap` (the distance at -10 s and at the death, `change` closing, opening or steady by NEAREST_GAP,
    `whose` the change shared out by each one's step along the line between them, MOVED_SHARE of it his, under NEAREST_GAP steady; the steps and his
    walk); `energy` his band (POOL_BANDS) at -10 s and at the death on C7's reading, "not read" or "hidden"; the facts the label is read from; and
    `rule`, the parts of his rule of thumb (R-1122) each apart and never combined: the team's living players against theirs at the first big hit (`alive`)
    and the victim's own fight (`where.group`), each up, even or down (the fight "alone" with no enemy in it); his team's own flag carried and by whom;
    the monk carrying. Whether his team is pushing their flagger, and whether the 8 Monk is in that push, are set by `nearest_push` where the plays are
    read (`record`); None until then. Rounded to the replay's tenth; seconds are match seconds."""
    import math
    from common import CAST_R
    F, m, M = E.F, E.m, E.M
    if getattr(E, "_near_ev", None) is None:
        by = collections.defaultdict(list)
        for e in m.o.get("ev") or []:
            if e[0] is not None and e[1] in ("cs", "hl", "sa", "co", "cr", "ir"): by[e[1]].append(e)
        E._near_ev = by
    by = E._near_ev
    pos = lambda z, u: (lambda q: None if not q else (q["x"], q["y"]))(m.snap(z, u))
    dist = lambda u: (lambda p, q: None if p is None or q is None else round(math.dist(p, q)))(pos(h, u), pos(a, u))
    T1 = int(round(td * 10)); T0 = T1 - NEAREST_LOOK_S * 10
    gap = {"at_-10": dist(T0), "at_death": dist(T1), "change": None, "whose": None, "monk_step_away": None, "victim_step_away": None, "monk_walked": None}
    P0h, P0a, P1h, P1a = pos(h, T0), pos(a, T0), pos(h, T1), pos(a, T1)
    if None not in (P0h, P0a, P1h, P1a):
        d0, d1 = math.dist(P0h, P0a), math.dist(P1h, P1a)
        ux, uy = (P0h[0] - P0a[0]) / max(d0, 1), (P0h[1] - P0a[1]) / max(d0, 1)
        mon = (P1h[0] - P0h[0]) * ux + (P1h[1] - P0h[1]) * uy
        vic = -((P1a[0] - P0a[0]) * ux + (P1a[1] - P0a[1]) * uy)
        g = mon + vic
        if abs(g) < NEAREST_GAP: whose = "steady"
        else:
            s_, m_, v_ = (1, mon, vic) if g > 0 else (-1, -mon, -vic)
            whose = ("opened" if s_ > 0 else "closed") + (", mostly the monk" if m_ >= MOVED_SHARE * abs(g) else ", mostly the victim" if v_ >= MOVED_SHARE * abs(g) else ", both")
        walked = round(sum(math.dist(pos(h, u), pos(h, u + 10)) for u in range(T0, T1, 10) if pos(h, u) and pos(h, u + 10)))
        gap.update(change="closing" if d1 < d0 - NEAREST_GAP else "opening" if d1 > d0 + NEAREST_GAP else "steady", whose=whose,
                   monk_step_away=round(mon), victim_step_away=round(vic), monk_walked=walked)
    st = collections.Counter()
    for u in range(T0, T1 + 1, 10):
        s = m.snap(h, u)
        if s: st[{"k": "knocked down", "d": "dead", "c": "casting", "m": "moving", "a": "attacking", "i": "idle"}.get(s["st"], "unknown")] += 1

    def kind(b):
        if b is None: return "no target"
        if b == h: return "himself"
        if b == a: return "the victim"
        if b in m.PL:
            if m.team(b) != m.team(a): return "an enemy"
            dv = (lambda p, q: None if p is None or q is None else math.dist(p, q))(pos(b, T1), pos(a, T1))
            return "a team mate near the victim" if dv is not None and dv <= CAST_R else "a team mate elsewhere"
        return "an NPC of his team" if m.team(b) == m.team(a) else "an enemy NPC" if m.team(b) else "an NPC"
    cb = collections.Counter(kind(e[3]) for e in by["cs"] if e[2] == h and T0 <= e[0] <= T1)
    intr = sum(1 for e in by["ir"] if e[2] == h and T0 <= e[0] <= T1)
    cos = sorted(e[0] for e in by["co"] if e[2] == h and e[3] == "crippled"); crs = sorted(e[0] for e in by["cr"] if e[2] == h and e[3] == "crippled")
    cov = set()
    for c in cos:
        j = bisect.bisect_left(crs, c)
        cov.update(range(max(c, T0), min(min(crs[j] if j < len(crs) else 10 ** 9, c + NEAREST_CRIP_CAP_S * 10), T1)))
    crip_s = len(cov) / 10
    sl, cl = _slowing_hexes(), lambda n: (n or "").replace(" (PvP)", "").replace(" PvP", "")
    hexes = sorted({cl(m.sk(e[4])) for e in by["sa"] if e[3] == h and T1 - NEAREST_HEX_S * 10 <= e[0] <= T1 and cl(m.sk(e[4])) in sl})
    carrying = h in m.carrier_at(T1) or any(h in m.carrier_at(u) for u in range(T0, T1, 20))
    En = m.energy()

    def band(t):
        try: r = En.pool_at(h, t)
        except Exception as ex: return f"not read ({type(ex).__name__})"
        return "not read" if r is None else "hidden" if r["pool"] is None else r["band"]
    if st.get("dead", 0) >= 1: label = NEAREST_LABELS[0]
    elif carrying: label = NEAREST_LABELS[1]
    elif st.get("knocked down", 0) >= NEAREST_HELD_S: label = NEAREST_LABELS[2]
    elif crip_s >= NEAREST_HELD_S or hexes: label = NEAREST_LABELS[3]
    elif cb.get("an NPC of his team"): label = NEAREST_LABELS[4]
    elif cb.get("a team mate elsewhere"): label = NEAREST_LABELS[5]
    elif cb.get("the victim") or cb.get("a team mate near the victim") or cb.get("himself"): label = NEAREST_LABELS[6]
    elif cb: label = NEAREST_LABELS[7]
    else: label = NEAREST_LABELS[8] if (gap["monk_walked"] or 0) >= NEAREST_GAP else NEAREST_LABELS[9]
    ud = lambda x, y: "up" if x > y else "even" if x == y else "down"
    grp = (facts.get("where") or {}).get("group")
    rule = {"team": ud(*facts["alive"]) if facts.get("alive") else None,
            "fight": None if not grp else "alone" if grp[1] == 0 else ud(grp[0], grp[1]),
            "own_flag_carried": bool((facts.get("flags") or {}).get("own_carried_by")), "own_carried_by": (facts.get("flags") or {}).get("own_carried_by"),
            "monk_carrying": carrying, "pushing_flagger": None, "eight_monk_in_push": None}
    return {"who": m.roles[h], "label": label, "gap": gap, "in_range_s": sum(1 for u in range(T0, T1 + 1, 10) if (dist(u) or 1e9) <= CAST_R),
            "energy": {"at_-10": band(td - NEAREST_LOOK_S), "at_death": band(td)}, "states": dict(st), "casts": dict(cb), "interrupted": intr,
            "crippled_s": crip_s, "slowing_hexes": hexes, "carrying": carrying, "rule": rule}


def nearest_push(D, plays):
    """Round 9, R9-2: on each death with `no_monk.nearest_did`, his rule's flag-push parts from the plays (step M's reading): `pushing_flagger`, a
    "push flagger" play of his team running at the first big hit; `eight_monk_in_push`, the nearest monk is the 8 Monk and among that push's players."""
    for d in D:
        x = (d.get("no_monk") or {}).get("nearest_did")
        if not x: continue
        u = d.get("first") if d.get("first") is not None else d["t"]
        ps = [p for p in plays if p.get("play") == "push flagger" and p.get("tm") == d["tm"] and p["t0"] <= u <= p["t1"]]
        x["rule"]["pushing_flagger"] = bool(ps)
        x["rule"]["eight_monk_in_push"] = x["who"] == "8 Monk" and any("8 Monk" in (p.get("who") or ()) for p in ps)


NO_MONK_WHERE = {"main team":"with his team's main group", "split": "on a split", "defending": "defending", "back": "coming back", "other": "away from his team's main group", "dead": "counted dead already at that second (the away list's reading of the second)"}


def no_monk_lines(x, start="the first big hit"):
    """Round 8, Job 4 (R-1122): the three facts of a death with no monk in range, in his order, with no fault word: where he was and with whom, the nearest
    monk and what he was doing, whether a monk had been in range in the NO_MONK_LOOK_S before and who moved out. [] for a record written without them."""
    if not x: return []
    w = x["where"]
    wh = ("running the flag" if w["phase"] == "carrying" else "going back for the flag") if w["why"] == "running" else NO_MONK_WHERE.get(w["why"], w["why"])
    grp = (f", in a group of {w['group'][0]} against {w['group'][1]}" if w["group"][1] else f", in a group of {w['group'][0]} with no enemy in it") if w.get("group") else ""
    L = [f"Where he was: {wh}{grp}" + (f" at {w['place']}" if w.get("place") else "") + f" at {start}."]
    mk = x.get("monk")
    if mk:
        L.append(f"Nearest monk: {mk['who']}, " + (f"{mk['at_hit']:,} away at {start}" if mk["at_hit"] is not None else f"with no position at {start}")
                 + f"; from {NO_MONK_LOOK_S} s before it to the death he was {mk['doing']}.")
    b = x.get("before")
    if b:
        if not b["in_range"]: L.append(f"Monk in range before: {mk['who']} was not in range of him in the {NO_MONK_LOOK_S} s before {start}.")
        elif b.get("moved") is None: L.append(f"Monk in range before: {mk['who']} was in range of him {b['s_before']} s before {start}; who moved out is not read ({b.get('not_read')}).")
        else: L.append(f"Monk in range before: {mk['who']} was in range of him {b['s_before']} s before {start}; "
                       + ("neither moved away: it was a step at the edge of range." if b["moved"] == "neither" else f"{'both moved' if b['moved'] == 'both' else b['moved'] + ' moved'} out of range."))
    return L


def death_rulings(E, d, a, tm, td, r):
    """His rulings of 2026-11-27 (night) on a death's account, R-811 to R-819, read on the record `deaths` has built:
    a missed prot is listed only where it would have saved him, a missed heal on a spike the same (a burst and a death with no spike keep theirs), each
    skill alone (R-812; one whose result is not told, the sum not balancing or the skill not read, stays and says so), no more than SHOWN_PER_MONK skills
    for a monk (R-817); the monks in reach, and "no monk in range" (R-815); too fast where every monk in reach had no time for the hits themselves
    (R-815); how long of the spike he held a set with no shield, and whether a shield would have saved him; the enchantments stripped from him, and
    for a prot what it would have stopped had it stayed (R-819); on a burst, the area damage that hurt him before it (R-818). Deep Wound left on him
    (R-823 as he amended it, 2026-11-29): a monk's removal is listed only where it, with its skill's heal, would have saved him."""
    from forensics import _act
    F, m, led = E.F, E.m, d.get("ledger")
    spike = bool(r is not None and r.get("hurt") is None)
    kept, dropped = [], []
    for x in d["faults"]:
        if x["kind"] == "deep wound":
            # his word of 2026-11-29 on R-823 ("it should account for the heal/prot/divine favour that would have come with the particular removal
            # skill"): a monk's missed removal is listed only where the removal, with what that skill heals, would have saved him (`removal_saves`: the
            # health Deep Wound gives back, then the skill's heal with its Divine Favor). Each removal alone, as the prots and heals are (R-812): one
            # that would not have saved him goes; one whose result is not told stays and says so; the two that give the most (R-817)
            sv = x.get("save") or {}
            lives = lambda k: (sv.get(k) or {}).get("lives")
            sk = sorted([k for k in x["skills"] if lives(k) is not False], key=lambda k: (not lives(k), -sum((sv.get(k) or {}).get(w) or 0 for w in ("gives", "stopped", "healed"))))[:SHOWN_PER_MONK]
            if sk: x["skills"] = sk; kept.append(x)
            else: dropped.append({"kind": x["kind"], "by": x["by"], "skills": x["skills"]})
            continue
        if x["kind"] not in ("prot", "heal") or x.get("save") is None: kept.append(x); continue
        gives = lambda k: sum(((x["save"].get(k) or {}).get("amount") or {}).get(w, 0) or 0 for w in ("stopped", "healed"))
        nothing = lambda k: x["kind"] == "prot" and (x["save"].get(k) or {}).get("amount") is not None and not gives(k)      # it would have done nothing: no chance, whether or not the sum balances
        short = lambda k: nothing(k) or ((x["save"].get(k) or {}).get("lives") is False and (x["kind"] == "prot" or spike))
        sk = sorted([k for k in x["skills"] if not short(k)], key=lambda k: (not (x["save"].get(k) or {}).get("lives"), -gives(k)))[:SHOWN_PER_MONK]
        if sk: x["skills"] = sk; kept.append(x)
        else: dropped.append({"kind": x["kind"], "by": x["by"], "skills": x["skills"]})
    d["faults"], d["short"] = kept, dropped
    mk = [h for h in F.players(tm) if h in E.monk and h != a and F.alive(h, d["first"])]
    d["in_reach"] = [m.roles[h] for h in mk if F.in_reach(h, a, d["first"], td)]
    near = min(((_far(F.dist(h, a, d["first"])), m.roles[h]) for h in mk), default=None)
    d["nearest"] = None if near is None or near[0] >= 1e9 else [near[1], int(round(near[0], -1))]
    d["reach_at_hit"] = reach_at_hit(E, a, [h for h in mk if m.roles[h] in d["in_reach"]], d["first"], td)
    if not d["in_reach"]:                                  # round 8, Job 4 (R-1122): no monk in range, measured and stated, no fault
        h_ = None if near is None or near[0] >= 1e9 else next(h for h in mk if m.roles[h] == near[1])
        d["no_monk"] = no_monk_facts(E, a, h_, tm, d["first"], td)
        if h_ is not None: d["no_monk"]["nearest_did"] = nearest_did(E, a, h_, tm, d["first"], td, d["no_monk"])     # round 9, R9-2 (R-1122)
    d["npc_20"] = npc_over_death(E, a, td)
    nt = [x for x in d["no_chance"] if x.get("no_time")]
    d["too_fast"] = bool(d["spike"] and nt and all(x["no_time"]["why"] == "fast" for x in nt) and len(nt) == len(d["no_chance"])
                         and not any(x["kind"] in ("prot", "heal") for x in d["faults"]) and not d.get("landed") and not d.get("begun"))
    if d.get("set"):
        n = held = 0
        u = d["first"]
        while u <= td + 1e-6:
            w = F.weapon_set(a, u); n += 1; held += bool(w is not None and "Shield" not in w["label"]); u += .1
        d["set"].update(held_s=round(max(0.0, td - d["first"]) * held / n, 1) if n else None, of_s=round(td - d["first"], 1))
    stop = ((led or {}).get("off_shield") or {}).get("shield_would_stop")
    d["shield_saves"] = interrupt_saves(E, a, led, stop) if stop else None
    d["stripped"] = []
    for q in E.R.get("strips", ()):
        if q["team"] != m.tag[3 - tm] or q["target"] != m.roles[a] or not (d["first"] - ATT_BEFORE_S <= q["t"] <= td): continue
        row = {"skill": q["skill"], "by": q["by"], "enchantment": q["enchantment"], "at": round(q["t"] - d["first"], 1), "prot": bool(q.get("prot"))}
        if row["prot"]:
            e = next((e for e in m.o.get("effects") or [] if e[2] == "e" and e[5] == a and e[0] is not None and e[1] is not None and abs(e[1] / 10 - q["t"]) <= .35 and tname(F, e[3]) == q["enchantment"].replace(" PvP", "")), None)
            w = None
            if e is not None and e[4] in m.PL:
                try: w = prot_would(E, e[4], F.sname(e[3]), a, q["t"] - cast_s(F.sdata(e[3])), True, led)
                except Exception: w = None
            if w and not w.get("unread"): row["would"] = {"stopped": w["stopped"], "healed": w["healed"], "lives": w.get("lives")}
        d["stripped"].append(row)
    d["hurt_before"] = hurt_before(E, a, d["first"]) if d["spike"] and d.get("hurt") else []


def credit(r):
    """R-733: what the defence did well on an attempt that did not kill, shown apart from the attack's faults and never as one: the prots and heals it cast
    on him that finished inside the seconds a chance is looked for (to CHANCE_S after the start), the spike skills it interrupted, and from the sum what was
    stopped before it landed (gvg.report's estimate, where it has a recap) and what was healed. What was there, no judgement."""
    g = r.get("ledger") or {}
    return {"prots": sorted({n for n, d_, o in r.get("prots_cast") or () if o == "finished" and d_ <= CHANCE_S}),
            "heals": sorted({n for n, d_, o in r.get("heals_cast") or () if o == "finished" and d_ <= CHANCE_S}),
            "interrupted": sorted({x["skill"] for x in r.get("missed") or () if x["kind"] == "interrupt" and x.get("taken")}),
            "stopped": (g.get("stopped") or {}).get("amount"), "healed": g.get("healed")}


def say_credit(c, name):
    nm = lambda s_: s_.replace(" PvP", "")
    P = ([f"prots in time ({', '.join(nm(k) for k in c['prots'])})"] if c["prots"] else []) + ([f"heals in time ({', '.join(nm(k) for k in c['heals'])})"] if c["heals"] else []) \
        + ([f"interrupted {', '.join(nm(k) for k in c['interrupted'])}"] if c["interrupted"] else [])
    amt = ([f"{c['stopped']} stopped before it landed"] if c.get("stopped") else []) + ([f"{c['healed']} healed"] if c.get("healed") else [])
    if not P and not amt: return ""
    return f"{name}'s credit, apart (R-733): " + ("; ".join(P) if P else "nothing cast in time") + (" (" + ", ".join(amt) + ")" if amt else "") + "."


def fails(E, atts):
    """Every spike that did not kill, with the attack's missed chances of the kinds he rules by name (RULED_KINDS; R-729, R-744), listed where the attack
    failed (R-714): a strip ready and in range at the first big hit with a prot on the target, and none came from 3 s before the first big hit to CHANCE_S
    after it (`chance_tests`, the one reading of taken and missed). A strip that took a prot off in those seconds is the strip taken (good play, R-729); one
    that came only later is kept apart as late (done out of time, R-713: not listed as a fault, since the record does not say it was ready at the first
    hit). The record holds what was there; its words are `say_fail`. Kept beside the plays as `flag_cost[rid].fails`; no play reads it."""
    F, m, T = E.F, E.m, chance_tests()
    names = sorted((F.name(a) for a in m.PL), key=len, reverse=True)
    who_what = lambda s_: next(([n, s_[len(n) + 1:]] for n in names if s_.startswith(n + " ")), [s_, ""])
    out = []
    for r in atts:
        if r["killed"]: continue
        tm = r["tm"]
        d = {"t": r["t"], "tm": tm, "team": r["team"], "on": m.tag[3 - tm], "target": r["target"], "id": E.agent.get((m.tag[3 - tm], r["target"])), "dmg": r["dmg"],
             "attackers": r["attackers"], "spread": r["spread"], "prots_up": r["prots_up"], "ledger": r.get("ledger"), "credit": credit(r)}
        faults, taken, late = [], [], []
        for kind in RULED_KINDS:
            tk, mi, lt = T[kind]
            if tk(r): taken.append(kind)
            elif mi(r) and kind == "let through":                # R-850: each prot or heal that landed for him with an interrupt ready, in the seconds a chance is looked for
                faults += [{"kind": kind, "by": [who_what(b_) for b_ in x["by"]], "skill": x["skill"], "monk": x["monk"], "at": x["at"], **({"tried": x["tried"]} if x.get("tried") else {})}
                           for x in r["missed"] if x["kind"] == kind and x.get("chance") and x.get("at", 0) <= CHANCE_S]
            elif mi(r): faults += [{"kind": kind, "by": [who_what(b_) for b_ in x["by"]], "prots": x.get("prots") or [], "amount": x.get("amount")} for x in r["missed"] if x["kind"] == kind and x.get("chance")]
            elif lt(r): late.append({"kind": kind, "at": min((a_ for a_, _p in r[kind].get("at", [])), default=None), "prot_off": bool(r[kind].get("prot_off"))})
        d.update(faults=faults, taken=taken, late=late)
        # stage 3: why it failed, from the attempt's own record: what it went into and Deep Wound (R-751); the target's own play beside it
        d["parts"] = {k: r.get(k) for k in ("stance", "walked", "into", "deep_wound")}
        out.append(d)
    return out


_CHECK = {}


def ruled_check(kind):
    """What the check on unseen matches says of a ruled kind (R-744: shown beside the fault as evidence): (verdict, difference in points of spikes that killed,
    taken against missed, like with like) from the last `cases.py attempts` kept in data/model/attempts_cases.json, or None where no report is kept."""
    if not _CHECK:
        import json, os
        p = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "model", "attempts_cases.json")
        _CHECK.update((json.load(open(p, encoding="utf-8")).get("x3") or {}) if os.path.exists(p) else {}); _CHECK.setdefault("", None)
    v = _CHECK.get(kind)
    return (v["verdict"], round(v["difference"], 1)) if v else None


RULED_SAY = {"strip": "a strip on a protted target", "let through": "a prot or heal let through with an interrupt ready"}
RULED_BY = {"strip": "R-729, R-744", "let through": "R-850"}


def say_fail(d, trig=None):
    """A spike that did not kill, in sentences: what it was, then the attack's ruled misses with what was there and the check's result beside them (R-744)."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    nm = lambda s_: s_.replace(" PvP", "")
    L = [f"{clk(d['t'])} {d['team']}'s spike on {d['on']}'s {d['target']} does not kill ({', '.join(d['attackers']) or 'nobody recorded'}): {d['dmg']} in 3 s, the big hits over {d['spread']} s"
         + (f"; on him at the first big hit: {', '.join(nm(k) for k in d['prots_up'])}." if d["prots_up"] else "; no prot on him at the first big hit.")]
    for kind in RULED_KINDS:
        X = [x for x in d["faults"] if x["kind"] == kind]
        own = lambda w: w[len(d['team']) + 1:] if w.startswith(d['team'] + ' ') else w
        if X and kind == "let through":                    # R-850: one sentence a prot or heal that landed, with who could have stopped it and with what
            ck = ruled_check(kind)
            ba = lambda v: f"{abs(v)} s {'before' if v < 0 else 'after'} the first big hit"
            L.append(f"Missed by {d['team']}, {RULED_SAY[kind]} (a fault by his ruling, {RULED_BY[kind]}): "
                     + "; ".join(f"the {x['monk']}'s {nm(x['skill'])} landed for him, begun {ba(x['at'])}, " + ("and " + " and ".join(f"the {own(w)}'s {nm(v)}" for w, v in x["by"]) + " was thrown at it and missed" if x.get("tried")
                                 else "with " + " and ".join(f"the {own(w)}'s {nm(v)}" for w, v in x["by"]) + " ready, in reach and with time to react") for x in X) + "."
                     + (f" The check on unseen matches: {ck[0]} (stopped against let through, {ck[1]:+.1f} points of spikes that killed)." if ck else " The check on unseen matches: not yet run on this reading."))
        elif X:
            ck = ruled_check(kind)
            L.append(f"Missed by {d['team']}, {RULED_SAY[kind]} (a fault by his ruling, {RULED_BY[kind]}): " + "; ".join(f"{own(w)} had {nm(v)}" for x in X for w, v in x["by"])
                     + " ready and in range, and none came from 3 s before the first big hit to 1.5 s after it"
                     + "".join(say_amounts({"kind": kind, "amount": x.get("amount")}) for x in X[:1]) + "."
                     + (f" The check on unseen matches: {ck[0]} (the strip taken against missed, {ck[1]:+.1f} points of spikes that killed)." if ck else " The check on unseen matches: not yet run on this reading."))
        elif kind in d["taken"] and kind == "strip": L.append(f"Done in time by {d['team']} (good play, R-729): {RULED_SAY[kind]}.")
        elif kind in d["taken"]: L.append(f"Done in time by {d['team']} (good play, R-836): a prot or heal of his monks' for him stopped, none let through with an interrupt ready.")
        for x in d["late"]:
            if x["kind"] != kind or x.get("at") is None: continue
            L.append(f"{d['team']}'s strip came in time ({x['at']:+.1f} s from the first big hit) but took off no prot or heal that counts (R-835, R-840)." if x["at"] <= CHANCE_S
                     else f"Out of time (R-713): {d['team']}'s strip came only {x['at']:+.1f} s from the first big hit.")
    if d.get("ledger"): L.append(say_ledger(d["ledger"]))
    if d.get("parts"):
        p_ = say_parts(d["parts"], trig)
        if p_: L.append(p_)
    if d.get("credit"):
        c_ = say_credit(d["credit"], d["on"])
        if c_: L.append(c_)
    return " ".join(L)


FAULT_SAY = {"prot": "a prot", "heal": "a heal", "interrupt": "an interrupt on a spike skill"}


def say_death(d, trig=None): return " ".join(death_lines(d, trig))


def say_sum(g):
    """The sum of a death in one short line, in the wording he settled (2026-11-27, night): what he had, what landed by kind, then only what is not nought
    (stopped, healed) and what the parts leave over. Where his health is not in the replay, or nothing landed in the record, `say_ledger` says so (R-460)."""
    if not g or g.get("start") is None or (not g["landed"] and g.get("end") == 0 and g.get("stopped") is None): return say_ledger(g)
    parts = [f"{g['hits']} in hits"] + [f"{g[k]} {w}" for k, w in (("npc", "from their NPCs"), ("degen", "in degen"), ("deep_wound", "from Deep Wound")) if g[k]]
    st = (g.get("stopped") or {}).get("amount")
    # the sum starts at his last sample before the first hit, which can lie a second or two before the time the head gives ("kept at or under 225 health from
    # 27:02" beside "241 health": Men v Crew 27:06), so its second is said; and what is left over is of the parts walked in the order they landed (a heal
    # fills him no further than his maximum, his health never falls under nought), so it need not be start + healed - landed (Men v Crew 27:20: 209 + 518 -
    # 715 = 12 beside "49 less": the readability test of 2026-11-29, afternoon)
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    back = g.get("deep_wound_back") or 0
    return (f"Sum: {g['start']} health of {g['max']} at {clk(g['from'])}; {g['landed']} landed ({', '.join(parts)})" + (f"; {st} stopped" if st else "") + (f"; {g['healed']} healed" if g.get("healed") else "")
            + (f"; {back} given back as Deep Wound ended" if back else "") + _unseen(g) + _overkill(g) + ".")


def _overkill(g):
    """What the last damage of a death did beyond his health, said so that the Sum adds up to nought by plain arithmetic: the last hit is counted whole in
    what landed, so on a death whose parts are all in the record start + healed + given back - landed comes to less than nought by that much (Men v Crew
    0:42: 265 + 132 - 412 = -15; twelve of that game's fourteen sums, and a reader had to work it out: the readability test of 2026-11-29, night). Only where
    the walk ended at nought (`_unseen` has nothing left over on the damage side): a death with damage the replay did not record has no overkill to tell."""
    if g.get("unread") != 0 or g.get("start") is None or g.get("end") != 0: return ""
    over = g["landed"] - g["start"] - (g.get("healed") or 0) - (g.get("deep_wound_back") or 0) - _unseen_parts(g)[0]
    return f"; the last damage went {over} past nought (overkill)" if over > 0 else ""


_over = lambda s_: f"over {s_} s" if s_ >= .1 else "at once"      # "the damage landed over 0.0 s" is "at once"


NOT_TOLD = "the record of this death does not tell it"      # a save not told on a death whose walk balances: none is expected (counted at every check of the reading)
EARLY_NOUGHT = "by the replay's record he was at nought before the second he died"      # why a save is not told, beside a Sum whose parts run out early (`death_lines`)
UNSEEN_SLACK = 2                                         # health: the parts are rounded one by one, so a point or two between them is rounding, not a gap


def _unseen_parts(g, raw=False):
    """(health he got back, damage he took) that the replay did not record, as `_unseen` says them; (0, 0) where the sum is not read. `raw`: the damage as
    the walk gives it, before it is said so that the line adds up (what is set against WOULD_BALANCE)."""
    ur = g.get("unread")
    if ur is None or g.get("start") is None or g.get("end") is None: return 0, 0
    h = g["end"] - ur                                    # where the walk ended
    plain = g["start"] + (g.get("healed") or 0) + (g.get("deep_wound_back") or 0) - g["landed"]
    lived = 0 if (g["end"] == 0 and h == 0) else max(0, h - plain)      # damage that landed on health the record did not give him, before the end
    if lived <= UNSEEN_SLACK: lived = 0
    got, took = lived + max(ur, 0), max(-ur, 0)
    # the damage not recorded is said so that the line adds up from the parts as they are said: each part is rounded on its own, and the walk's own
    # figure can lie a point from them (Men v NwAy 12:06: 227 + 99 - 284 = 42 beside "41 of the damage he took": the readability test of 2026-11-29, late night)
    said = plain + got - g["end"]
    if not raw and took and abs(said - took) <= UNSEEN_SLACK: took = max(said, 0)      # nought: the parts as said add up, and nothing is said
    return got, took


def _unseen(g):
    """What the parts of a sum leave over, in a player's words and so that the line adds up by plain arithmetic (the readability test of 2026-11-29, evening:
    "49 less than the parts give, taken in the order they landed" beside 209 + 518 - 715 = 12 could not be read). The parts are walked in the order they landed
    (`ledger`): his health never falls under nought and a heal fills him no further than his maximum. Where the walk ends above his health at the end, the
    replay did not record that much of the damage he took; where damage landed on health the record did not give him and he lived through it (the walk stood
    at nought and went on), or the walk ends under his health at the end, it did not record that much of the health he got back. With both said:
    start + healed + given back + health unseen - landed - damage unseen = his health at the end. A death whose walk ends at nought has nothing left over:
    what the last hit did beyond his health is overkill, not a gap."""
    got, took = _unseen_parts(g)
    if not got and not took: return ""
    return ("; the replay did not record " + " and ".join(([f"{got} of the health he got back (regeneration, a weapon set changed or healing it did not see)"] if got else [])
                                                          + ([f"{took} of the damage he took"] if took else [])))


# The fault lines of a death, by how they begin, and the word the head gives each (R-883). The match report's exporter holds the same table
# (`tools/report/export.py` MISSED_WORDS): a new kind of fault line is added to both.
FAULT_LINES = (("Missed Deep Wound:", "Deep Wound removal"), ("Missed Prot:", "prots"), ("Late Prot", "prots"), ("Missed Heal:", "heals"), ("Late Heal", "heals"),
               ("Missed Interrupt:", "interrupts"), ("Shield set:", "shield set"), ("Trigger Fault:", "trigger fault"), ("Positioning:", "positioning"),
               ("Cast into a ready interrupt", "cast into an interrupt"))
_TAIL = "\x00"                                           # where the head's "Missed: ..." goes, until the lines are written


def fault_lines(lines):
    """The fault lines among a death's lines (R-883): what the head names and what a count of the death's faults counts."""
    return [l for l in lines[1:] if l.startswith(tuple(b for b, _ in FAULT_LINES))]


def _head_faults(L):
    kinds = []
    for l in fault_lines(L):
        w = next(w for b, w in FAULT_LINES if l.startswith(b))
        if w not in kinds: kinds.append(w)
    L[0] = L[0].replace(_TAIL, " Missed: " + ", ".join(kinds) + "." if kinds else " Nothing missed.")
    return L


def death_lines(d, trig=None):
    """A death in sentences (R-329), one a line, in the wording of the match report as he settled it on his marks of Men v Crew (2026-11-27, night; R-820)
    and of RACK v hdm and Men v NwAy (2026-11-28; R-822 to R-827: his own play under "Trigger Fault:", his place under "Positioning:", "Context:", Deep Wound
    left in the form of the other missed chances with whether its removal would have saved him, what was done for him one line a player with what each
    prot stopped or blocked, a spell lost to Shame said as that):
    the head (what killed him, the damage from the first big hit to the death, the damage inside 3 s, what was missed by kind); the sum; on a burst what
    hurt him before it (R-818); what applied to him at the spike, each only where it applies (the set he held and for how long, and whether a shield would
    have saved him; enchantment prevention; his monks' disables, R-813; enchantments stripped, R-819); his own play; one line for each missed chance (Missed
    Prot, Missed Heal, Missed Interrupt, and Late Prot or Late Heal for a cast begun too late to land, R-821: who was available, what was ready, his energy, what it would have done and by when), none ranked (R-713); what was
    done for him (Success) and what was tried and failed; then what was no fault and why (no monk in range, too fast, a monk's hands full, R-815). No ruling
    numbers in the words. Times are match times, and seconds are counted from the first big hit."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    nm = lambda s_: s_.replace(" PvP", "")
    mine = lambda s_: nm(s_[len(d["team"]) + 1:] if s_.startswith(d["team"] + " ") else s_)      # a team mate is said by his role alone
    ba = lambda v: f"{abs(v)} s {'before' if v < 0 else 'after'}"
    if d.get("pact"):                                    # R-783: a pact kill is a why of its own; nothing else is read on it
        return [f"{clk(d['t'])} {d['team']}'s {d['who']} dies as the {d['pact']['by']} dies: he had resurrected the {d['pact']['by']} {round(d['t'] - d['pact']['cast'])} s before (a pact kill)."]
    sp = d.get("span") or {"dmg": d["dmg"], "s": round(d["t"] - d["first"], 1)}
    burst = bool(d["spike"] and d.get("hurt"))
    spike = bool(d["spike"] and not burst)
    start = "the first big hit" if d["spike"] else "the start of the damage"
    saved = "saved the spike" if spike else "saved him"
    # why a save is not told, in the line's own terms ("the sum does not balance" stood beside a Sum that does, once what the replay did not record is said:
    # Men v Crew 27:20, the readability test of 2026-11-29, night). It is one of two things (`saves`: the walk ends more than WOULD_BALANCE above nought, or
    # reaches nought well before the death): the replay missed that much of the damage he took, which the Sum says, or by its record he was at nought
    # before he died, so it missed health he still had
    # Where the Sum itself names health the replay did not record and no overkill, the line names that health too, so that the two read as one thing (Men v
    # Crew 27:20: "at nought before the second he died" beside a Sum of "did not record 37 of the health he got back": the test of 2026-11-29, late night)
    gt_, tk_ = _unseen_parts(d.get("ledger") or {})
    early_why = f"the replay did not record {gt_} of the health he got back, so {EARLY_NOUGHT}" if gt_ and not _overkill(d.get("ledger") or {}) else EARLY_NOUGHT
    wk = d.get("walk")
    if wk is None:                                       # a record written before the walk was kept on it: told from the damage reason being absent, as it was
        why_not = (f"the replay did not record {tk_} of the damage he took" if _unseen_parts(d.get("ledger") or {}, raw=True)[1] >= WOULD_BALANCE      # rounded: a walk that ends at 60.4 is not told (BcS's 7 Monk, 2c764dac 11:16)
                   else early_why) if (d.get("ledger") or {}).get("start") is not None else "his health is not in the replay here"
    else:                                                # from the record itself (`deaths`, `walk`): the walk ends more than WOULD_BALANCE above nought, or it reaches nought well before the death
        why_not = f"the replay did not record {tk_ or wk['ends']} of the damage he took" if wk["over"] else early_why if wk["early"] else NOT_TOLD
    told = lambda v: f" and {saved}" if v else ", not enough on its own to save him" if v is False else f"; whether that would have saved him is not told: {why_not}"
    words = {"prot": "prots", "heal": "heals", "interrupt": "interrupts", "deep wound": "Deep Wound removal"}
    shamed = [trig[i] for i in d.get("shamed") or ()] if trig is not None else []      # a monk's prot or heal on him lost to Shame (R-739)
    # R-883: the head names every kind of fault line that follows it, his own play and the shield set with the missed chances, so that the head, the rows'
    # count and the match report's count are one count. It is made from the lines themselves, once they are written (`_head_faults`).
    tail = "" if d.get("nothing_landed") else _TAIL
    head = f"{clk(d['t'])} {d['team']}'s {d['who']} dies "
    if spike: L = [head + f"to a spike: {sp['dmg']} in {sp['s']} s; {d['dmg']} inside 3 s.{tail}"]
    elif burst: L = [head + f"to a burst on a hurt player: {sp['dmg']} in {sp['s']} s, {_of_health(sp['dmg'], d['hurt'])}; {d['dmg']} inside 3 s.{tail}"]
    elif d.get("kept"): L = [head + f"with no spike on him, kept at or under {danger_line_words()} from {clk(d['first'])}: {d['dmg']} landed in those {sp['s']} s.{tail}"]
    else: L = [head + f"with no spike on him: {d['dmg']} landed between {clk(d['first'])} and his death.{tail}"]
    if d.get("ledger"): L.append(say_sum(d["ledger"]))
    n20 = d.get("npc_20")                                # round 8, item A4: NPC damage over the death's own 20 s (R-985) beside the sum's, where either has any
    if n20 and (n20["npc"] or (d.get("ledger") or {}).get("npc")):
        tot = n20["npc"] + n20["players"]
        L.append(f"NPC damage: {n20['npc']:,} of the {tot:,} the enemy landed on him in the {DEATH_Y_S} s before his death came from their NPCs ({round(100 * n20['npc'] / tot) if tot else 0}%)"
                 + (f"; {(d.get('ledger') or {}).get('npc') or 0} of it in the sum." if d.get("ledger") else "."))
    if d.get("took"): L.append(f"His death took the {' and the '.join(d['took'])} with it (a pact kill).")
    if d.get("nothing_landed"): return _head_faults(L + ["No fault: the record does not show what killed him."])
    for hb in d.get("hurt_before") or ():
        L.append(f"Hurt before the burst: {hb['amount']} of area damage from {nm(hb['skill'])} cast on the {hb['on']} ({hb['n']} hit{'s' if hb['n'] != 1 else ''}, "
                 + (f"{hb['from']} to {hb['to']}" if hb['from'] != hb['to'] else f"{hb['from']}") + f" s before {start}).")
    # what applied to him at the spike: said only where it applies
    st, stop = d.get("set"), ((d.get("ledger") or {}).get("off_shield") or {}).get("shield_would_stop")
    if st and not st["shield"] and st.get("has_shield") and stop:      # only where a shield would have stopped something
        import re
        lab = re.sub(r" #\d+", "", st["label"]).lower()
        L.append(f"Shield set: {lab} held for {st.get('held_s')} s of the {st.get('of_s')} s {'spike' if spike else 'burst' if burst else 'it took'}. A shield would have stopped {stop} damage{told(d.get('shield_saves'))}.")
    if d.get("shroud") and any("Shadow Shroud" in (x.get("barred") or ()) for x in d["no_chance"]):
        L.append(f"Enchantment Prevention: Shadow Shroud was on him from {d['shroud'][0]} s to {d['shroud'][1]} s after {start}; no prot fault.")
    said = set()                                         # (monk, hex or disabling skill) said on the Disables line: not said again as "No fault"
    for q in d.get("monks") or ():
        sp_ = q.get("spans") or {}
        span = lambda k: f" from {sp_[k][0]} s to {sp_[k][1]} s" if k in sp_ else ""
        P = ([f"was knocked down ({nm(q['down'][1])}) {ba(q['down'][0])} {start}"] if q.get("down") else []) + (["was Dazed"] if q.get("dazed") else []) \
            + [f"had {h_}{span(h_)}" for h_ in q.get("hexed") or ()] + [f"had {', '.join(nm(k) for k in sk)} disabled by {by}{span(by)}" for by, sk in q.get("disabled") or ()] \
            + ([f"had an unknown spell disabled by {q['thief'][0]} at {q['thief'][1]} s; returns at {q['thief'][2]} s"] if q.get("thief") else [])
        said |= {(q["who"], k) for k in list(q.get("hexed") or ()) + [by for by, _ in q.get("disabled") or ()]}
        L.append(f"Disables: {q['who']} " + "; ".join(P) + ". No fault.")
    # the other team's player is said with his team, as on the trigger line ("Enemy good play: the Mesmer put the Shadow Shroud on him" on the death of Men's
    # Mesmer read as the dying player: the readability test of 2026-11-29, evening)
    foe_ = lambda r: f"{d['by']}'s {r}" if d.get("by") else f"the enemy's {r}"
    gp = [f"{foe_(by) if by else 'an enemy'} stopped {mk}'s {sk}" + (f" with {w}" if w else "") + f" {ba(at)} {start}" for by, w, mk, sk, at in d.get("good") or ()] \
         + [f"{foe_(q['down_by'])} knocked down {q['who']} ({nm(q['down'][1])}) {ba(q['down'][0])} {start}" for q in d.get("monks") or () if q.get("down") and q.get("down_by")]
    if d.get("shroud"):                                  # R-849: kept by name, the attack's good play (no enchantment could be cast on him while it was on)
        who_ = foe_(d["shroud_by"]) if d.get("shroud_by") else "an enemy"
        gp.append(f"{who_} put the Shadow Shroud on him" if any("Shadow Shroud" in (x.get("barred") or ()) for x in d["no_chance"])      # its seconds are on the line above
                  else f"{who_}'s Shadow Shroud was on him from {d['shroud'][0]} s to {d['shroud'][1]} s after {start}: no enchantment could be cast on him")
    if gp: L.append("Enemy good play: " + "; ".join(gp) + ".")      # R-836: the attack's credit, apart from our faults (Rule 18)
    for q in d.get("stripped") or ():
        w = q.get("would")
        L.append(f"Stripped: {nm(q['skill'])} took {nm(q['enchantment'])} off him {ba(q['at'])} {start}"
                 + ("" if not q.get("prot") else "; what it would have stopped is not read" if not w else f"; it would have stopped {w['stopped']} damage" + (f" and healed {w['healed']}" if w.get("healed") else "") + told(w.get("lives"))) + ".")
    # his own play, each on a line of its own and under its own label (his marks of Men v NwAy): a trigger he walked into is a Trigger Fault (or Context
    # where it is none: a monk casting through Backfire, a spell lost to a Shame that landed as he began it), where he stood is Positioning, crits while
    # moving are Context
    for s_ in d.get("stance") or ():
        L.append(("Trigger Fault: " if s_["fault"] else "Context: ") + "he had " + stance_words(s_)
                 + ("." if s_["fault"] else " (against attacks it blocks more than it adds)." if "spells" in s_ else " (it cannot be dropped at will)."))
    for w in ([trig[i] for i in d.get("walked") or ()] if trig is not None else []) + shamed:
        if w["kind"] == "shame" and not w.get("fault", True): continue      # no fault: said where the cast is, under "Attempted, failed"
        L.append(("Trigger Fault: " if w.get("fault", True) else "Context: ") + say_trigger(w, plain=True, foe=d.get("by")))
    pa, fo, cm = d.get("place"), d.get("followed"), d.get("crits_moving")
    if POSITIONS_PAUSED: pa = fo = None                   # R-834
    if pa and pa.get("too_deep"):
        L.append(f"Positioning: {d['who']} is {pa['past']} past his own front line (the {pa['front']}, his most forward team mate)"
                 + (f", his nearest monk {pa['monk']} away." if pa.get("monk") is not None else ", no monk of his alive."))
    if fo: L.append(f"Positioning: {d['who']} had followed the {fo['who']}, who was too deep ({fo['past']} past the rest of the front line): he stood {fo['monk_past']} past it himself, {fo['dist']} from him.")
    if cm: L.append(f"Context: {cm['n']} critical melee hit{'s' if cm['n'] != 1 else ''} for {cm['amount']} landed on him while he was moving.")
    # gvg.report's energy model gives the least and the most he can have had: one figure where they are one, "between" where they are not ("(56 to 56)" read
    # as an unexplained pair: the readability test of 2026-11-29, afternoon)
    energy = lambda x: ("his energy not known" if not x.get("energy") else f"sufficient energy ({x['energy'][0]})" if x["energy"][0] == x["energy"][1]
                        else f"sufficient energy (between {x['energy'][0]} and {x['energy'][1]})")
    self_ = lambda w: f"{w} himself" if w == d["who"] else w      # the dying player's own chance is said as his own
    def removal(x, k):                                     # one removal of a monk's: what taking Deep Wound off would have given back and healed, and whether and by when it would have saved him
        v = (x.get("save") or {}).get(k)
        if v is None: return f"{nm(k)} would have given back {x['gives']} health; whether that would have saved him is not told: the sum of this death is not read"
        w = ((f"{nm(k)} would have given back {v['gives']} health" if v["gives"] else f"{nm(k)} would have landed before the Deep Wound did")
             + (f" and stopped {v['stopped']} damage" if v.get("stopped") else "") + (f" and healed for {v['healed']}" if v.get("healed") else ""))
        if v["lives"]: return w + f" and {saved} if cast within {v['by']} s of {start}"
        if v["lives"] is False: return w + ", not enough on its own to save him" + (f" ({v['short']} short)" if v.get("short") else "")
        return w + "; whether that would have saved him is not told: " + ("its prot is not read here" if v.get("unread") else why_not)
    for x in (x for x in d["faults"] if x["kind"] == "deep wound"):
        L.append(f"Missed Deep Wound: Deep Wound stayed until death, with {mine(x['by'])} available to cast, {', '.join(nm(k) for k in x['skills'])} ready, in range, {energy(x)}. "
                 + "; ".join(removal(x, k) for k in x["skills"][:SHOWN_PER_MONK]) + ".")
    if "dw_left" in d and not any(x["kind"] == "deep wound" for x in d["faults"]):
        # Deep Wound stayed on him and no removal is listed as missed: why, monk by monk, from the record (the readability test of 2026-11-29: Men v Crew
        # 2:04 could not say it). A removal that was a chance and would not have saved him (`short`, R-860), then every monk with no chance.
        def dw_no(x):
            by, sk = mine(x["by"]), ", ".join(nm(k) for k in x.get("skills") or ())
            if x.get("none"): return {"not carried": f"{by} carries no condition removal", "cast": f"{by} did cast {sk} on him", "dead": f"{by} was dead",
                                      "out of reach": f"{by} was out of range with {sk}", "not ready": f"{by} had no moment to cast {sk} (on recharge, or his hands full)"}[x["none"]]
            if x.get("busy_on"): return f"{by} was busy on {mine(x['busy_on'])}, who was under pressure"
            if x.get("spiked"): return f"{by} was himself under a spike"
            if x.get("pressed"): return f"{by} was himself under pressure"
            if x.get("barred"): return f"{by} could not cast {sk} through {', '.join(x['barred'])}"
            if x.get("disabled"): return f"{by}'s {sk} disabled by {', '.join(x['disabled'])}"
            if x.get("no_time"):
                v = x["no_time"]
                if v["why"] == "fast": return f"{by}'s {sk}: too fast (it was on him {v['had']} s before he died; his fastest removal needed {v['need']} s to see it and cast)"
                return f"{by} was casting {nm(v['casting'])}" + (f" on the {mine(v['on'])}" if v.get("on") and mine(v["on"]) != by else "") + " as it landed and could not take it off before the death"
            return f"{by} was out of energy"
        # the monks with nothing to cast or dead are said together ("Prot and 7 Monk carry no condition removal"), the others one by one
        some = lambda w: [mine(x["by"]) for x in d["dw_left"] if x.get("none") == w]
        both_ = lambda v, one, more: [f"{' and '.join(v)} {one if len(v) == 1 else more}"] if v else []
        P_ = ([f"{mine(x['by'])}'s {', '.join(nm(k) for k in x['skills'])} would not have saved him" for x in d.get("short") or () if x["kind"] == "deep wound"]
              + [dw_no(x) for x in d["dw_left"] if x.get("none") not in ("not carried", "dead")]
              + both_(some("dead"), "was dead", "were dead") + both_(some("not carried"), "carries no condition removal", "carry no condition removal"))
        L.append("No fault: Deep Wound stayed on him until death" + (": " + "; ".join(P_) if P_ else ": his team has no backline monk to take it off") + ".")
    def would(x, k):                                       # one skill of a missed prot or heal: what it would have done, and whether and by when it would have saved him
        v, am = (x.get("save") or {}).get(k), (x.get("amounts") or {}).get(k)
        if v is None:
            if x["kind"] == "prot": return f"{nm(k)}: " + ("no rule for it, not read" if am is None else "not read, " + ("no rank is known for it" if "rank" in am else "his health is not in the replay here"))
            return f"{nm(k)}: what it would have healed is not measured"
        a_ = v["amount"]
        does = " and ".join(([f"stopped {a_['stopped']} damage"] if a_.get("stopped") or (not a_.get("healed") and "after" not in a_) else []) + ([f"healed {a_['healed']}"] if a_.get("healed") else []))
        w = f"{nm(k)} would have {does or 'healed nothing before he died'}"
        if a_.get("later"):                                # a heal that comes as its enchantment ends counts only inside the window; one that something must set off, never
            w += f" (its own heal of {a_['later']} comes {a_['after']:g} s after the cast, after his death)" if a_.get("after") else f" with the cast (its own healing, {a_['later']} a cast on average, comes only as he attacks or casts)"
        if x["kind"] == "prot" and am and am.get("usual"): w += f" (at the usual rank, {am['rank']})"
        if v["lives"] and v.get("first") is not None:      # a heal that saves him only from a later start: at the monk's first chance he had not the health missing to take it
            return w + (f" and {saved} if cast between {v['first']} s and {v['by']} s after {start}" if v["by"] > v["first"] else f" and {saved} if cast {v['first']} s after {start}") + f" (at {v['from']} s, his first chance, it was not enough)"
        if v["lives"]: return w + f" and {saved} if cast within {v['by']} s of {start}"
        if v["lives"] is False: return w + ", not enough on its own to save him" + (f" ({v['short']} short)" if v.get("short") else "")
        return w + f"; whether that would have saved him is not told: {why_not}"
    for kind in ("prot", "heal"):
        for x in (x for x in d["faults"] if x["kind"] == kind):
            me, e_ = mine(x["by"]) + (" himself" if x.get("self") else ""), energy(x)
            sk = ", ".join(nm(k) for k in x["skills"])
            if "too_late" in x:                            # the cast he began too late; ready then: that skill, and what else of the kind he had (his mark on RACK v hdm, 6:15)
                bg = nm(x.get("began") or x["skills"][0])
                h_ = (f"Late {kind.capitalize()}: {me} started {bg} {round(d['t'] - d['first'] - x['too_late'], 1)} s before he died, too late to land; he had "
                      + ("it" if [nm(k) for k in x["skills"]] == [bg] else sk) + f" ready {x['at']} s after {start}, {e_}.")
            else: h_ = f"Missed {kind.capitalize()}: {me} available to cast, {sk} ready, {e_}."
            L.append(h_ + " " + "; ".join(would(x, k) for k in x["skills"]) + ".")
    X = [x for x in d["faults"] if x["kind"] == "interrupt"]
    if X:                                                  # the interrupts thrown and missed, each said once; then those ready and not thrown; one interrupt stops one skill
        went, held = collections.Counter({nm(k): v for k, v in (d.get("spike_casts") or {}).items()}) or collections.Counter(nm(x["skill"]) for x in X), collections.OrderedDict()
        for x in X:
            if x.get("tried"): continue
            for who_, what in x["by"]:
                if nm(what) not in held.setdefault(mine(who_), []): held[mine(who_)].append(nm(what))
        I = [f"{self_(mine(w))} threw {nm(v)} at {nm(x['skill'])} and missed" for x in X if x.get("tried") for w, v in x["by"]]
        I += [f"{self_(w)} available to cast, {'/'.join(v)} ready, sufficient energy" for w, v in held.items()]
        best = max((x for x in X if x.get("amount")), key=lambda x: x["amount"]["damage"], default=None)
        L.append("Missed Interrupt: " + "; ".join(I) + f". {sum(went.values())} spike skill{'s' if sum(went.values()) != 1 else ''} cast ({'; '.join(f'{v}x {k}' for k, v in went.items())})."
                 + ("" if best is None else f" Interrupt on 1 {nm(best['skill'])} would have prevented {best['amount']['damage']} damage{told(best.get('saves'))}."))
    if d.get("caught"): L.append("Cast into a ready interrupt inside this kill attempt: " + " ".join(say_caught(c, plain=True) for c in d["caught"]))
    # what was done for him, one line a player (his mark on Men v NwAy, 9:20). A heal with what the replay records for that cast, the heal that comes as its
    # enchantment ends counted in; a prot with what gvg.report's recap of the death credits that player's skill: what it stopped and the attacks it
    # blocked, said once, after his last cast of it (the recap gives one figure a skill, not one a cast). Where the recap credits a prot that blocks with
    # nothing, it blocked nothing; a prot that takes a share off every hit (Aura of Faith), which the recaps never credit, is said by its own rule
    rec = (d.get("ledger") or {}).get("stopped")
    stop = {(mine(b_[0]), nm(b_[1])): (b_[2], b_[3] if len(b_) > 3 else 0) for b_ in ((rec or {}).get("by") or ()) if b_[1]}
    by_p, last = collections.OrderedDict(), {}
    for i, c in enumerate(d.get("landed") or ()):
        by_p.setdefault(c["who"], []).append((i, c)); last[(c["who"], nm(c["skill"]))] = i
    count = collections.Counter((c["who"], nm(c["skill"])) for c in d.get("landed") or ())
    for who_, C in by_p.items():
        P_ = []
        for i, c in C:
            key = (who_, nm(c["skill"]))
            w = f"{who_} cast {nm(c['skill'])} " + ("during the spike window" if c["at"] >= 0 and d["spike"] else f"{ba(c['at'])} {start}") + (f", healing for {c['healed']}" if c.get("healed") else "")
            if c["kind"] == "prot" and last[key] == i:
                amt, blk = stop.get(key, (0, 0))
                both = f" (his {count[key]} casts of it together)" if count[key] > 1 else ""
                if amt or blk: w += ", " + " and ".join(([f"stopping {amt}"] if amt else []) + ([f"blocking {blk} attack{'s' if blk != 1 else ''}"] if blk else [])) + both
                elif (c.get("did") or {}).get("stopped"): w += f", stopping about {c['did']['stopped']} by its own rule ({c['did']['share']}% off what landed while it was up" + (", at the usual rank" if c["did"].get("usual") else "") + ")"
                elif c.get("did"): w += ", stopping nothing: nothing landed on him while it was up"
                elif c.get("blocks") and rec is not None and "by" in rec: w += ", blocking nothing" + both
            P_.append(w + ".")
        L.append("Success: " + " ".join(P_))
    for who_, what, skill in d.get("interrupted") or (): L.append(f"Success: {mine(who_)} interrupted {nm(skill)} with {nm(what)}.")
    if d.get("begun"):                                     # a cast the interrupt record gives to Shame is said as lost to Shame, not as interrupted (his mark on RACK v hdm, 6:28)
        lost = lambda n_, d_: next((w for w in shamed + ([trig[i] for i in d.get("walked") or ()] if trig is not None else []) if w["kind"] == "shame" and w["skill"] == nm(n_) and abs(d["first"] + d_ - w["began"]) <= .15), None)
        how = lambda n_, d_, o_: o_ if o_ != "interrupted" or lost(n_, d_) is None else "lost to Shame" + ("" if lost(n_, d_).get("fault", True) else f", which landed {lost(n_, d_)['seen']} s before it failed: no time to cancel")
        # a cast already said on a "Late Prot" or "Late Heal" line (begun too late to land, R-821) is not said a second time here (the readability test of
        # 2026-11-28: one late Blessed Light on two lines read as two casts)
        late = [(x["kind"], nm(x.get("began") or x["skills"][0]), x["too_late"]) for x in d["faults"] if "too_late" in x]
        B_ = [b for b in d["begun"] if not any(b[0] == k_ and nm(b[1]) == n_ and abs(b[2] - u_) <= .15 for k_, n_, u_ in late)]
        # who began it (the fifth item; a record written before it was kept has four, and names nobody as before)
        art = lambda n_: f"{'an' if nm(n_)[:1] in 'AEIOU' else 'a'} {nm(n_)}"
        if B_: L.append("Attempted, failed: " + "; ".join((f"{self_(mine(b[4]))} began {art(b[1])} {ba(b[2])} {start}" if len(b) > 4 and b[4] else f"{art(b[1])} begun {ba(b[2])} {start}")
                                                          + f" ({how(b[1], b[2], b[3])})" for b in B_) + ".")
    for x in d.get("reach_at_hit") or ():                # round 8, item A5: a monk in reach who was out of range at the first big hit, and when he came in range
        L.append(f"In range: {mine(x['who'])} "
                 + (f"was {x['at_hit']:,} away at {start}" if x["at_hit"] is not None else f"had no position at {start}") + f", in range {x['in_from_s']} s after it.")
    L += no_monk_lines(d.get("no_monk"), start)          # round 8, Job 4 (R-1122): the facts of a death with no monk in range, stated, never a fault
    # what was no fault, and why (R-815): no monk in range before all else, then too fast, then each monk's own reason
    if not d.get("in_reach") and "in_reach" in d and not any(x.get("self") for x in d["faults"]) and not d["no_chance"]:
        L.append("No fault: no monk in range" + (f" (the nearest, {d['nearest'][0]}, at {d['nearest'][1]:,})." if d.get("nearest") else "."))
    elif d.get("too_fast"):
        nt = [x["no_time"] for x in d["no_chance"]]
        L.append(f"No fault: too fast. The damage landed {_over(nt[0]['had'])}; the fastest save needed {min(v['need'] for v in nt)} s to see the hit and cast.")
    else:
        seen, fast = collections.OrderedDict(), {}       # fast: {monk: (the seconds the damage landed over, the least his fastest save needed)}
        for x in d["no_chance"]:
            by = mine(x["by"])
            if x.get("busy_on"): k = f"{by} was busy on {mine(x['busy_on'])}, who was under pressure"
            elif x.get("spiked"): k = f"{by} was himself under a spike"
            elif x.get("pressed"): k = f"{by} was himself under pressure"
            elif x.get("barred"):
                if "Shadow Shroud" in x["barred"] or all((by, h_) in said for h_ in x["barred"]): continue      # said on the lines above
                k = f"{by} could not cast through {', '.join(x['barred'])}"
            elif x.get("disabled"):
                if all((by, h_) in said for h_ in x["disabled"]): continue
                k = f"{by}'s {', '.join(nm(v) for v in x['skills'])} disabled by {', '.join(x['disabled'])}"
            elif x.get("no_time"):
                v = x["no_time"]
                k = (by, "fast" if v["why"] == "fast" else f"he was casting {nm(v['casting'])}" + (f" on the {mine(v['on'])}" if v.get("on") and mine(v["on"]) != by else "") + " as it began and could not land a cast before the death", v)
                seen.setdefault(k[:2], []).extend(nm(n_) for n_ in x["skills"] if nm(n_) not in seen.get(k[:2], []))
                if v["why"] == "fast" and v.get("had") is not None and v.get("need") is not None: fast[by] = (v["had"], min(v["need"], fast.get(by, (0, v["need"]))[1]))
                continue
            else: k = f"{by} was out of energy"
            seen.setdefault(k, None)
        for k, v in seen.items():
            # "too fast" with its seconds, as the line for the whole death gives them (Men v Crew 2:04: a burst of 0.5 s "too fast for them" beside other rows'
            # "the fastest save needed 0.45 s": the monk's own fastest save needed more than the 0.5 s; the readability test of 2026-11-29, evening)
            secs = f" (the damage landed {_over(fast[k[0]][0])}; his fastest save needed {fast[k[0]][1]} s to see the hit and cast)" if k[1] == "fast" and k[0] in fast else ""
            if isinstance(k, tuple): L.append(f"No fault: {k[0]}'s {', '.join(v[:3])}, in range and ready: " + (f"too fast for {'it' if len(v) == 1 else 'them'}{secs}" if k[1] == "fast" else k[1]) + ".")
            else: L.append(f"No fault: {k}.")
    # a Sum that ends in overkill beside a line that says he was at nought before he died: the Sum says the same thing (the parts run out early, so what
    # went past nought is not the last hit's excess alone)
    if any(EARLY_NOUGHT in l for l in L):
        import re
        L = [re.sub(r"; the last damage went (\d+) past nought \(overkill\)", r"; these parts come to \1 under nought and reach it before the second he died: the replay missed health he still had", l) if l.startswith("Sum:") else l for l in L]
        # ... and a Sum that names neither that nor health not recorded (the walk stood at nought, not under it: Fun's 8 Monk, 94d74d87 7:28) says it too
        L = [l + " By these parts he is at nought before the second he died: the replay missed health he still had."
             if l.startswith("Sum:") and "reach it before the second he died" not in l and "of the health he got back" not in l else l for l in L]
    # a Sum with parts the replay did not record carries no overkill, so a reader had no figure to check its "saved" and "not enough" against (RACK v hdm
    # 5:20, 6:15, 7:07: the readability test of 2026-11-29, late night). The Sum says where the parts in the record leave him, which is what `saves`,
    # `prot_would` and `interrupt_saves` count against: under nought, a save had to make up more than that; at or above nought (the damage that killed
    # him is not all in the record), it has to leave him with more at the end; and either way keep him above nought from the second it lands (a walk can
    # go under nought in its last third of a second and come back: hook's Warrior, d93289f2 9:43, where 17 stopped is not enough beside "9 above
    # nought"; a prot's gain can be lost to a later heal that no longer fits: Apes's 8 Monk, ce2082b0 16:36). Only where a verdict is told on the death.
    if d.get("raised"):                                  # brought back by a resurrection skill before the base res: said, so that a count of his team's living a few seconds on is read right
        rs_ = d["raised"]
        L.append(f"Context: he was brought back {rs_['after']} s later, at {clk(rs_['at'])}, by {mine(rs_['by'])}'s {nm(rs_['skill'])}.")
    af_ = say_after(d, clk, mine, nm)                    # step 13b: how long he lay dead and to what; the resurrections stopped on him
    if af_: L.append(af_)
    g = d.get("ledger") or {}
    if g.get("start") is not None and g.get("end") == 0 and _unseen(g) and not _overkill(g):
        import re
        if any(re.search(r"and saved (the spike|him)|not enough on its own to save him", l) for l in L[2:]):
            p_ = g["start"] + (g.get("healed") or 0) + (g.get("deep_wound_back") or 0) - g["landed"]
            way = "and above nought from the second it lands"
            say = (f" On the parts it did record he ends {-p_} under nought: a save had to make up more than {-p_}, and keep him above nought from the second it lands." if p_ < 0
                   else f" On the parts it did record he ends at nought with nothing to spare: a save is counted where it leaves him with more at the end, {way}."
                   if p_ <= UNSEEN_SLACK                # a point or two is rounding (the parts are rounded one by one)
                   else f" On the parts it did record he ends {p_} above nought, so what killed him is not all in the record: a save is counted where it "
                        f"leaves him with more than that at the end, {way}.")
            L = [l + say if l.startswith("Sum:") else l for l in L]
    return _head_faults(L)


def say_faults(p, x, D, teams, FL=None, CT=None, ATT=None, PRS=None, TRG=None, BAL=None, POS=None, THR=None):
    """The faults of a play in sentences (stage X4): the deaths of the team making the play with the checked chances it missed, then the enemy's apart (scored
    the same way, never a fix, R-299), each with its replay time; then the two measures that come close to the outcome itself, said as context and never as a
    fault (`spike_kill_share`, `dmg`). x is the play's execution record, D the match's deaths (`deaths`). None where the play has no record."""
    if x is None or "deaths" not in x: return None
    foe = next((t for t in teams if t != p["team"]), "the enemy")
    def side(sd, name):
        L = [D[i] for i in x["deaths"][sd]]
        if not L: return f"{name}: nobody of its players in this play died, so no fault is listed (R-714)."
        n = sum(len(d["faults"]) for d in L)
        return f"{name}: {len(L)} death{'s' if len(L) != 1 else ''}, {n} missed chance{'s' if n != 1 else ''}. " + " ".join(say_death(d, TRG) for d in L)
    ctx = []
    for sd, name in (("own", p["team"]), ("their", foe)):
        v = x.get(sd)
        if not v: continue
        k, dm = v.get("spike_kill_share"), v.get("dmg")
        ctx.append(f"{name} " + ("made no spike" if k is None else f"killed with {100 * k:.0f}% of its spikes") + ("" if dm is None else f" and did {dm:.0f} damage a living player a 10 s"))
    def attack(sd, name):                                  # the spikes that did not kill, with the strip missed (R-729, R-744, R-714)
        L = [FL[i] for i in (x.get("fails") or {}).get(sd, ())] if FL is not None else []
        if not L: return ""
        W = [d for d in L if d["faults"] or d["late"]]
        has = lambda d, k: any(x["kind"] == k for x in d["faults"])
        return (f" {name}'s spikes that did not kill: {len(L)}, {sum(1 for d in L if has(d, 'strip'))} with a strip missed (a fault by his ruling, R-744)"
                + f", {sum(1 for d in L if 'strip' in d['taken'])} with the strip in time, {sum(1 for d in L if has(d, 'let through'))} with a prot or heal let through, an interrupt ready (R-850)."
                + (" " + " ".join(say_fail(d) for d in W) if W else ""))
    def threw(sd, name):                                   # R-841: the spikes thrown, said on the play's row: how many, how many landed too little to be a kill
        L = [THR[i] for i in (x.get("thrown") or {}).get(sd, ())] if THR is not None else []      # attempt (no other line of the row holds those), and each one that met Aegis
        if not L: return ""
        A = [r for r in L if r.get("aegis")]
        return (f" {name}'s spikes thrown (R-837): {len(L)}, {sum(1 for r in L if not r['attempt'])} of them landing too little to be a kill attempt"
                + f", {len(A)} into Aegis." + (" " + " ".join(say_thrown(r) for r in A[:6]) + (f" And {len(A) - 6} more." if len(A) > 6 else "") if A else ""))
    def play_level(sd, name):                              # faults tied to no kill attempt, always listed on the play's row by kind, with their count (R-745)
        out = ""                                           # a cast caught is a fault only at a death (R-789) and is said on that death (`death_lines`); the rest is context (`caught_by_player`)
        obj = x.get("objective") if sd == "own" else {"offence": "defence", "defence": "offence"}.get(x.get("objective"))
        W = [TRG[i] for i in (x.get("walked") or {}).get(sd, ())] if TRG is not None else []
        for k in TRIGGER_SAY:                              # stage 3: by kind, each with its count and amount (R-745)
            K = [w for w in W if w["kind"] == k]
            if not K: continue
            n, amt = sum(w.get("n", 1) for w in K), sum(w.get("amount") or 0 for w in K)
            out += f" {name}, {TRIGGER_SAY[k]}: {n}" + (f", {amt} damage" if amt else "") + ". " + " ".join(say_trigger(w, obj) for w in K)
        Bl = [BAL[i] for i in (x.get("balled") or {}).get(sd, ())] if BAL is not None else []
        for reach, words in (("adjacent", "more than one player hit by one adjacent-damage cast (R-722)"), ("nearby", "more than one player hit by one cast that reaches nearby foes (R-787)"),
                             ("in the area", "more than one player hit by one cast that reaches foes in the area (R-787)")):
            K = [b for b in Bl if b["reach"] == reach]
            if K: out += f" {name}, {words}: {len(K)}, {sum(b['amount'] for b in K)} damage on the players beyond the target. " + " ".join(say_balled(b) for b in K[:6]) + (f" And {len(K) - 6} more." if len(K) > 6 else "")
        Ps = [POS[i] for i in (x.get("positions") or {}).get(sd, ())] if POS is not None else []
        for k in POSITION_SAY:                             # stage 5: by kind, each with its count and amount (R-745): seconds for Flail lock, damage for the others
            K = [w for w in Ps if w["kind"] == k]
            if not K: continue
            amt = f"{round(sum(w['s'] for w in K), 1)} s" if k == "flail" else f"{sum(w['n'] for w in K)} hit{'s' if sum(w['n'] for w in K) != 1 else ''}, {sum(w['amount'] for w in K)} damage"
            out += f" {name}, {POSITION_SAY[k]}: {len(K)}, {amt}. " + " ".join(say_position(w) for w in K[:6]) + (f" And {len(K) - 6} more." if len(K) > 6 else "")
        return out
    # question 3 (R-732): where the play's job is to kill, every kill attempt it made over the whole play, each with its sum and the enemy's credit apart (R-733)
    q3 = ""
    if asks_q3(p, x) and ATT is not None and PRS is not None and "attempts" in x:
        q3 = " " + say_q3(p["team"], foe, [ATT[i] for i in x["attempts"]["own"]], [PRS[i] for i in x["pressure"]["own"]], p["t0"], p["t0"] + x["s"], FL, brief=True)
    return (side("own", p["team"]) + attack("own", p["team"]) + threw("own", p["team"]) + play_level("own", p["team"]) + q3
            + " Apart, the enemy it met (never a fix, R-299): " + side("their", foe) + attack("their", foe) + threw("their", foe) + play_level("their", foe)
            + (" Context, not a fault: " + "; ".join(ctx) + "." if ctx else ""))


def asks_q3(p, x):
    """Is question 3 asked of this play (why a team that should have killed did not)? Where its job is to kill (`objective`, R-709), and on every numbers
    advantage from the side that has it, whatever the call it made there (R-732: the window is the whole numbers advantage; R-557: a team up on numbers
    keeps trying to kill)."""
    return x.get("objective") == "offence" or (p.get("play") == "numbers" and p.get("numbers_side") in ("up", "strong side", "after a wipe"))


def say_q3(team, foe, A, P, t0, t1, FL=None, brief=False):
    """Question 3 in sentences (R-732: why a team that should have killed did not, read over the whole numbers advantage, attempt by attempt): every kill
    attempt of `team` in [t0, t1], spikes (A) and pressure attempts (P), then each one that did not kill with its sum (R-734), the attack's ruled misses and
    the enemy's credit apart (R-733). A pressure attempt that only carries a spike on (`after_spike`) is that spike's and is not counted again. FL: the
    match's failed spikes (`fails`), whose sentences carry the strip missed."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    P = [q for q in P if q.get("after_spike") is None]
    n, k = len(A) + len(P), sum(1 for r in A + P if r["killed"])
    tg = len({r["id"] for r in A + P})
    if not n: return f"Question 3 (R-732), {clk(t0)} to {clk(t1)}: {team} made no kill attempt: no spike (400 on one player inside 3 s, or most of a hurt player's health) and nobody of {foe} kept in danger."
    L = [f"Question 3 (R-732), {clk(t0)} to {clk(t1)}: {team} made {n} kill attempt{'s' if n != 1 else ''} on {tg} player{'s' if tg != 1 else ''} ({len(A)} spike{'s' if len(A) != 1 else ''}, "
         f"{len(P)} time{'s' if len(P) != 1 else ''} a player kept in danger), {k} killed."]
    by_t = {(d["t"], d["id"]): d for d in FL or ()}
    for r in sorted(A + P, key=lambda r: r["t"]):
        if brief and r.get("kind") != "pressure" and not r["killed"]:        # said in full beside it already: the time, the target and the sum only
            L.append(f"{clk(r['t'])} spike on the {r['target']}, he lived. " + say_ledger(r.get("ledger")) + " " + say_credit(credit(r), foe))
        elif r["killed"]: L.append(f"{clk(r['t'])} the {r['target']} dies ({'spike' if r.get('kind') != 'pressure' else 'kept in danger'}). " + say_ledger(r.get("ledger")))
        elif r.get("kind") == "pressure": L.append(say_pressure(r) + " " + say_credit(credit(r), foe))
        else: L.append(say_fail(by_t[(r["t"], r["id"])]) if (r["t"], r["id"]) in by_t else say_attempt(r))
    return " ".join(x.strip() for x in L if x)


def say_even(row, ATT, PRS, FL=None):
    """An even 8v8's row in sentences (R-731): both teams read as trying to kill, each by question 3."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    a, b = row["teams"]
    k = row.get("n", 8)
    if row.get("main"): L = [f"{clk(row['t0'])} to {clk(row['t1'])}, an even {k}v{k} at the main fight while a split is out ({', '.join(row['splits'])}; {row['s']} s; execution only, no decision, R-914): "
                             "no play of the main fight gives it another job, so both teams are read as trying to kill."]
    else: L = [f"{clk(row['t0'])} to {clk(row['t1'])}, an even {k}v{k} with no other job ({row['s']} s; execution only, no decision, R-731" + (", R-781" if k != 8 else "") + "): both teams are read as trying to kill."]
    for team, foe in ((a, b), (b, a)):
        sd = row["sides"][team]
        L.append(say_q3(team, foe, [ATT[i] for i in sd.get("attempts", ())], [PRS[i] for i in sd.get("pressure", ())], row["t0"], row["t1"], FL))
    return "\n".join(L)


# ------------------------------------------------------------------ round 2 (R-908 to R-924): the lists, saving a flag run (3.1), the checks of the data
# The specification is docs/opus/execution-round2-draft.md; the build notes are in docs/engine_notes/44-round-2.md.
_LISTS = {}
_WHEN = {}
_FIGURES = {}
GROUP_RULES = {             # each group's rule over the skill tags (R-921); the named exceptions are in data/model/round2_lists.json
    2: lambda t: bool(set(t.get("removes") or ()) & {"conditions", "hexes"}) and bool(set(str((t.get("on") or {}).get("removes") or "").split(",")) & {"ally", "self"}),
    3: lambda t: "stops disables" in (t.get("parts") or ()),
    1: lambda t: bool(t.get("speeds_up")),
    4: lambda t: "stops damage" in (t.get("parts") or ()) and (t.get("on") or {}).get("stops damage") == "foe",
    7: lambda t: t.get("reads") == "read" and "slows" in (t.get("parts") or ()) and (t.get("on") or {}).get("slows") == "foe" and not t.get("not_snare"),      # `_slows`
}


def group(n):
    """Round 2's list n (R-921): the names of the skills its rule takes from the tag file, less the skills he left out, with those he put in. A missing
    file, a group not built yet or an exception that names no tagged skill stops the reading (R-460)."""
    if not _LISTS:
        import json, os
        here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        d = json.load(open(os.path.join(here, "data", "model", "round2_lists.json"), encoding="utf-8"))["groups"]
        for k, g in d.items():
            rule = GROUP_RULES[int(k)]
            for nm in list(g.get("out") or ()) + list(g.get("in") or ()):
                if nm not in tags(): raise KeyError(f"round2_lists.json, group {k}: {nm!r} is not in the tag file")
            for nm in g.get("when") or ():
                if nm not in tags(): raise KeyError(f"round2_lists.json, group {k}: {nm!r} is not in the tag file")
            _LISTS[int(k)] = frozenset((n_ for n_, t in tags().items() if rule(t) and n_ not in (g.get("out") or ()))) | frozenset(g.get("in") or ())
            _WHEN[int(k)] = {nm: v["when"] for nm, v in (g.get("when") or {}).items()}
    return _LISTS[n]


def group_when(n, name):
    """The condition he set on a skill of list n (R-921: Godspeed only while enchanted, "Lead the Way!" only with an ally in earshot, Steam only where the
    pusher is Burning), or None."""
    group(n)
    return _WHEN[n].get(name)


def usual_defence_wait():
    """The usual wait of a pushed runner from his defence being ready with a pusher to use it on (or his own stance or self-heal ready with a pusher on
    him) to his using it, in seconds: the middle one of the chances taken, measured by a run and kept in data/model/round2_lists.json (`figures`), as
    `usual_wait` is. A missing figure stops the reading (R-460)."""
    if "defence" not in _FIGURES:
        import json, os
        here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        v = json.load(open(os.path.join(here, "data", "model", "round2_lists.json"), encoding="utf-8"))["figures"]["usual_defence_wait_s"]["s"]
        if not (isinstance(v, (int, float)) and v > 0): raise ValueError(f"round2_lists.json, figures.usual_defence_wait_s: {v!r} is no length of time")
        _FIGURES["defence"] = float(v)
    return _FIGURES["defence"]


def usual_wait():
    """The usual wait for a Cripple or a slowing hex on a runner to be taken off, in seconds from the first chance to the removal landing (R-941: a
    removal is late against it): the middle one of the removals that came after a chance, measured by a run (`moments.py all` prints the run's own beside
    it) and kept in data/model/round2_lists.json (`figures`), so that every match is read against the same figure. A missing figure stops the reading
    (R-460)."""
    if "wait" not in _FIGURES:
        import json, os
        here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        v = json.load(open(os.path.join(here, "data", "model", "round2_lists.json"), encoding="utf-8"))["figures"]["usual_removal_wait_s"]["s"]
        if not (isinstance(v, (int, float)) and v > 0): raise ValueError(f"round2_lists.json, figures.usual_removal_wait_s: {v!r} is no length of time")
        _FIGURES["wait"] = float(v)
    return _FIGURES["wait"]


def _takes(F, sid, what):
    """Does this skill of group 2 take `what` ("conditions" or "hexes") off, and can it only be used on its own caster?  (takes it, self only)"""
    t = tag_of(F, sid)
    if t is None or tname(F, sid) not in group(2): return False, False
    return what in (t.get("removes") or ()), (t.get("on") or {}).get("removes") == "self"


def aimed(E):
    """Every skill a player began on another agent, {target: [(caster, skill id, start s, end s or None, how it ended)]}: the casts of `Forensics.casts`,
    and beside them the bow attack skills, which the replay opens (`cs`) and never closes (Pin Down at 2:42.6 in Men v RACK 45cf6756, its hit at 2:43.8):
    such a skill ends at its caster's first hit on that target inside BOW_LAND_S ("finished"), and where no hit follows how it ended is not known (None:
    a miss, a block or a cancel, which the record does not tell apart)."""
    if getattr(E, "_aimed", None) is None:
        F, m = E.F, E.m
        F.casts()
        out, closed = collections.defaultdict(list), {(c[0], c[2]) for c in F._casts}
        for c in F._casts:
            if c[1] is not None and c[5] is not None and c[5] != c[0]: out[c[5]].append((c[0], c[1], c[2], c[3], c[4]))
        hits = collections.defaultdict(list)
        for e in F.ev:
            if e[1] == "dm" and isinstance(e[2], int) and isinstance(e[3], int): hits[(e[2], e[3])].append(e[0] / 10)
        for e in F.ev:
            if e[1] != "cs" or e[2] not in m.PL or e[4] is None or e[3] is None or e[3] == e[2] or (e[2], e[0] / 10) in closed: continue
            if "Attack" not in (F.sdata(e[4]).get("type") or ""): continue
            t = e[0] / 10
            land = next((u for u in hits.get((e[2], e[3]), ()) if t < u <= t + BOW_LAND_S), None)
            out[e[3]].append((e[2], e[4], t, land, "finished" if land is not None else None))
        for L in out.values(): L.sort(key=lambda x: x[2])
        E._aimed = out
    return E._aimed


BOW_LAND_S = 2.5            # a bow attack skill lands inside this long of its start (a longbow's 2.025 s swing halved and its flight at full range, with room; Claude's)
KD_S = 2                    # a knockdown holds a player this long (as `Forensics.ready` and `_down_at` read it)
CRIPPLE_SLOW = 0.5          # a Crippled player moves 50% slower (knowledge/mechanics.md)
LATE_REMOVAL = 1.5          # a removal is late where it lands more than this many times the usual wait after the first chance (R-941, his figure: "50% slower than the usual removal is late")
SAVE_DEATH_S = 10           # a chance fed a death where the runner died within this long of it (the specification's 3.1; Opus's, his to overrule)


def _slow_of(sd):
    """How much slower a hex makes the foe it is on, from its own text ("moves 66% slower"); None where the text gives no figure."""
    import re
    x = re.search(r"(\d+)% slower", sd.get("desc") or "")
    return int(x.group(1)) / 100 if x else None


def _rank_of(E, a, sd):
    """The rank a player has in a skill's attribute: gvg.report's where it has one for him, else the usual rank of those who carry the skill (`usual_rank`).
    (rank or None, read at the usual rank)"""
    import movepower
    mine = movepower._ranks().get((E.rid, E.m.nm(a))) or {}
    r = mine.get(sd.get("attr"))
    if r is not None: return r, False
    return usual_rank((sd.get("name") or "").replace(" (PvP)", ""), sd.get("attr")), True


def _free_to(E, h, tgt, sid, sd, u, end):
    """Could player h cast skill sid on tgt at second u and have it land by `end`? The test of a monk's chance (`Forensics.chances`), one moment of it: he
    is alive and in reach, the skill off recharge and not disabled, his hands free and his own aftercast over, the cast (doubled by Daze for a spell) done
    by `end`, no enchantment onto a target under Shadow Shroud, no spell on an ally through Shame, nothing through Diversion, himself not under pressure
    (R-790), and not out of energy by gvg.report's model."""
    from common import CAST_R
    F = E.F
    ty = sd.get("type") or ""
    if h != tgt and _far(F.dist(h, tgt, u)) > CAST_R: return False
    if u + cast_s(sd) * (2 if "Spell" in ty and F.dazed_at(h, u) else 1) > end + 1e-6: return False
    if not F.ready(h, sid, sd, u, hands=True) or F.in_aftercast(h, u): return False
    if ("Enchantment" in ty and F.barred(tgt, "enchant", u)) or F.barred(h, "skill", u) or ("Spell" in ty and h != tgt and F.barred(h, "ally spell", u)): return False
    if h != tgt and sum(d[3] for d in F.damage_on(h, u - 2, u)) >= PRESSED: return False
    En = E.m.energy()
    return not (En.ok and (En.at(h, u) or {}).get("out") == "yes")


def _first_free(E, h, tgt, sk, lo, hi, end):
    """The first moment from lo to hi (tenths) at which h could cast one of his skills sk on tgt and land it by `end`: (second, [skill names]) or None."""
    F, u = E.F, lo
    while u <= hi + 1e-6:
        ok = [F.sname(sid) for sid, sd in sk if _free_to(E, h, tgt, sid, sd, u, end)]
        if ok: return round(u, 1), ok
        u += .1
    return None


def _slow_ctx(E):
    """What `_slow_rows` reads of the whole match, built once: every death by player, who stopped each interrupted cast, and the enemy players the push
    record has on each flagger (its backline monks left out)."""
    if getattr(E, "_slowctx", None) is None:
        F = E.F
        F.casts()
        deaths = collections.defaultdict(list)
        for e in F.ev:
            if e[1] == "dt": deaths[e[2]].append(e[0] / 10)
        stopped = {}                                           # (caster, start of his cast) -> (who stopped it, with what)
        for c in F._casts:
            if c[4] == "interrupted": stopped[(c[0], c[2])] = F.stopped_by(c)
        pushers = collections.defaultdict(set)                 # flagger -> the enemy players the push record has on him, its backline monks left out
        for r in E.M.flag_pushes(): pushers[r["flagger"]] |= {b for b in r["ids"] if b not in E.monk}
        E._slowctx = (deaths, stopped, pushers)
    return E._slowctx


def _slow_rows(E, a, tm, t0, t1, row, ATT=None, kds=True, whats=("snare", "knockdown", "spell")):
    """What was done to slow player a of team tm from t0 to t1 and what his team and he did about it, each given to `row(t, side, kind, **fields)`: the
    one reading behind a flag run (`flag_saves`, which says what each kind is) and a split player's escape from a collapse (`escapes`). `whats`: the
    kinds of skill begun on him that an interrupt chance is read for; `kds`: his knockdowns and their prevention; `ATT`: the kill attempts he lived
    through with a prot ahead (None: not read)."""
    from common import CAST_R, PUSHFLAG_GAP_S
    from forensics import can_self
    F, m, M = E.F, E.m, E.M
    En, A_ = m.energy(), aimed(E)
    usual = usual_wait()
    is_intr = lambda sd: intr_kind(sd) is not None
    kd_skill = lambda sd: "Knockdown" in (sd.get("causes") or [])
    _deaths, stopped, pushers = _slow_ctx(E)
    mates, foes = F.players(tm), F.players(3 - tm)
    acts = collections.defaultdict(list)           # enemy player -> the seconds he hit the runner or began a skill on him, on this run
    for u, b, tg, _n in E.dm:
        if tg == a and t0 <= u <= t1: acts[b].append(u)
    for c in A_.get(a, ()):
        if c[0] in foes and t0 <= c[2] <= t1: acts[c[0]].append(c[2])
    for b in acts: acts[b].sort()
    def on_since(b, t):
        """Since when enemy player b has been on the runner at t: the first of his hits and skills on him with no break longer than PUSHFLAG_GAP_S
        up to t (the push record's own break); None where he landed nothing on him in that long before t."""
        first = None
        for u in reversed([u for u in acts.get(b, ()) if u < t - 1e-6]):
            if (first if first is not None else t) - u > PUSHFLAG_GAP_S: break
            first = u
        return first
    # the stretches he was slowed: Cripple and the slowing hexes, from the effects record
    slow = []
    for e in m.o.get("effects") or []:
        if e[5] != a or e[0] is None: continue
        s_, e_ = e[0] / 10, (e[1] / 10 if e[1] is not None else None)
        if e[2] == "c" and e[7] == "crippled": what, fam, frac = "Crippled", "conditions", CRIPPLE_SLOW
        elif e[2] == "h" and e[3] and _slows(tname(F, e[3])): what, fam, frac = tname(F, e[3]), "hexes", _slow_of(F.sdata(e[3]))
        else: continue
        if not (t0 <= s_ <= t1): continue          # begun on the run (one he took the flag up with is not this run's)
        slow.append((s_, min(e_ if e_ is not None else t1, t1), e_, what, fam, frac, e[4], tname(F, e[3]) if e[3] else None))
    slow.sort(key=lambda x: x[0])
    # 1. skills begun on him by the other team: the interrupt chance, and the mirror
    for c in A_.get(a, ()):
        by, sid, cs, ce, how = c
        if by not in foes or not (t0 <= cs <= t1): continue
        sd = F.sdata(sid); name = tname(F, sid)
        what = "snare" if name in worth("flag") else "knockdown" if kd_skill(sd) else "spell" if name in worth("defensive") and "Spell" in (sd.get("type") or "") else None
        if what not in whats: what = None
        if how == "interrupted":
            w = stopped.get((by, cs))
            if w is not None and w[0] in mates: row(ce if ce is not None else cs, "good", "interrupted", skill=name, of=m.roles[by], by=[F.name(w[0]) + " " + w[1]], self=w[0] == a, what=what)
            continue
        if what is None or how != "finished": continue
        kd = next((k for k in F.kds_on(a, cs, ce + .6) if k[1] == by), None) if what == "knockdown" else None
        sl = next((x for x in slow if x[6] == by and cs <= x[0] <= ce + 1.5 and (x[7] == name or x[3] == name)), None) if what == "snare" else None
        came = what == "spell" or kd is not None or sl is not None
        cost = KD_S if kd is not None else round((sl[1] - sl[0]) * sl[5], 1) if sl is not None and sl[5] is not None else 0 if what == "spell" else None
        if what == "snare" and came: row(sl[0], "their good", "snare landed", skill=name, by=[F.name(by)], cost_s=cost)
        if what == "knockdown" and came: row(kd[0], "their good", "knockdown landed", skill=name, by=[F.name(by)], cost_s=cost)
        took, u = ce - cs, cs + REACT_S
        ready = [(f, F.name(f) + " " + F.sname(i)) for f in mates for i, sd_i in _role_skills(F, f, is_intr)
                 if can_stop(sd_i, sd) and took + 1e-6 >= REACT_S + intr_time(sd_i) and _far(F.dist(f, by, u)) <= intr_range(F, f, sd_i, u)
                 and _ready(F, f, i, sd_i, u) and not F.in_aftercast(f, u) and not (En.ok and (En.at(f, u) or {}).get("out") == "yes")]
        tried = [r for r in E.ia if r[2] == by and r[1] in mates and cs - .5 <= r[0] <= ce and not r[3]]
        if not came or not (ready or tried): continue
        who_ = [(r[1], F.name(r[1]) + " " + F.sname(r[5])) for r in tried] or ready
        row(cs, "count" if what == "spell" else "fault", "not interrupted", what=what, skill=name, of=m.roles[by], by=[n_ for _f, n_ in who_][:4], self=any(f == a for f, _n in who_),
            cost_s=cost, **({"tried": [r[4] for r in tried]} if tried else {}))
    for i in m.o.get("interrupts") or []:           # the mirror: interrupts landed on him; and his own on a player pushing him (R-922: Rapid Fire)
        if i[0] is None or not (t0 <= i[0] / 10 <= t1): continue
        if i[3] == a and i[1] in foes: row(i[0] / 10, "their good", "interrupt landed", skill=tname(F, i[4]) if i[4] else None, by=[F.name(i[1]) + (" " + F.sname(i[2]) if i[2] else "")])
        elif i[1] == a and i[3] in foes and i[5] != a and (i[3] in pushers.get(a, ()) or on_since(i[3], i[0] / 10) is not None):
            row(i[0] / 10, "good", "interrupted", skill=tname(F, i[4]) if i[4] else None, of=m.roles[i[3]], by=[F.name(a) + (" " + F.sname(i[2]) if i[2] else "")], self=True, what="pusher")
    # 2. every stretch he was slowed: who took it off, who could have, and when
    ends = collections.defaultdict(list)           # when each condition or hex on him ended, to tell which one a removal took (R-922)
    for e in m.o.get("effects") or []:
        if e[5] == a and e[1] is not None and e[2] in "ch": ends[e[2]].append((e[1] / 10, e[7] if e[2] == "c" else tname(F, e[3]) if e[3] else None))
    for s_, e_, raw_end, what, fam, frac, src, skill in slow:
        rem = []                                   # removals of this kind cast on him while it was on: (start, end, caster, skill id, took this one, what else it took)
        for h in mates:
            for c in F._by_agent.get(h, ()):
                if c[1] is None or c[4] != "finished" or c[3] is None or not F.cast_on(c, a) or not (s_ <= c[3] <= e_ + .3) or not _takes(F, c[1], fam)[0]: continue
                this = raw_end is not None and abs(c[3] - raw_end) <= .3
                other = sorted({n_ for u, n_ in ends["c" if fam == "conditions" else "h"] if abs(u - c[3]) <= .3 and n_ and n_ != ("crippled" if fam == "conditions" else what) and n_ != "attack"})
                rem.append((c[2], c[3], h, c[1], this, other))
        rem.sort()
        took_it = next((r for r in rem if r[4]), None)
        stop = took_it[0] if took_it else e_       # a chance is a moment before the removal that took it was begun, or before it ran out
        ch = []
        for h in mates:
            sk = [(sid, F.sdata(sid)) for sid in (m.A[h].get("bar") or []) if sid and _takes(F, sid, fam)[0] and (h == a or not _takes(F, sid, fam)[1]) and (h != a or can_self(F.sdata(sid)))]
            if not sk: continue
            x = _first_free(E, h, a, sk, s_ + REACT_S, stop - .05, e_)
            if x is None: continue
            mine = next((r for r in rem if r[2] == h and r[0] >= x[0] - 1e-6), None)       # his own removal after that moment, whatever it took
            if mine is not None and not mine[4] and mine[5]: continue      # R-922 (c): he cast a removal and the record shows it took another condition: nothing he could do
            upto = mine[0] if mine else stop
            then = [[F.sname(c[1]), F.name(c[5]) if c[5] in m.PL else None] for c in F._by_agent.get(h, ()) if c[1] is not None and x[0] <= c[2] < upto - 1e-6 and not F.cast_on(c, a)]
            cut = [c for c in F._by_agent.get(h, ()) if c[1] is not None and c[4] == "interrupted" and x[0] <= c[2] <= e_ and F.cast_on(c, a) and _takes(F, c[1], fam)[0]]     # he began a removal for it on him and it was interrupted: said with the chance (what happened, as a resurrection stopped is; the fault's side is not changed by it)
            ch.append({"by": F.name(h), "id": h, "skills": x[1], "at": round(x[0] - s_, 1), "then": then, "after_s": round(e_ - x[0], 1),
                       **({"stopped": [[F.sname(c[1]), round(c[2] - s_, 1), (lambda w: (F.name(w[0]) + " " + w[1]) if w else None)(stopped.get((h, c[2])))] for c in cut]} if cut else {}),
                       **({"own_removal": [F.sname(mine[3]), round(mine[0] - s_, 1), "took it" if mine[4] else ("took " + ", ".join(mine[5])) if mine[5] else "took nothing the record shows"]} if mine else {}),
                       **({"self": True} if h == a else {})})
        cost = None if frac is None else round((e_ - s_) * frac, 1)
        wait = round(took_it[1] - s_ - min(c_["at"] for c_ in ch), 1) if took_it is not None and ch else None
        slower = None if wait is None else round((wait / usual - 1) * 100)             # R-941: how much slower than the usual removal, in per cent
        late = slower is not None and wait > LATE_REMOVAL * usual
        row(s_, "fault" if ch and (took_it is None or late) else "context", "slowed", what=what, skill=skill, by=[F.name(src)] if src in m.PL else ["an archer"] if what == "Crippled" and skill == "Pin Down" else [],
            archer=bool(what == "Crippled" and skill == "Pin Down" and src not in m.PL), s=round(e_ - s_, 1), ran_out=took_it is None,
            removed=None if took_it is None else {"by": F.name(took_it[2]), "skill": F.sname(took_it[3]), "at": round(took_it[1] - s_, 1)},
            others=[{"by": F.name(r[2]), "skill": F.sname(r[3]), "at": round(r[1] - s_, 1), "took": r[5]} for r in rem if not r[4]],
            chances=ch, cost_s=cost, after_s=max((c_["after_s"] for c_ in ch), default=0), wait_s=wait, slower_pct=slower, late=late)
        if took_it is not None and not ch: row(took_it[1], "good", "removed", what=what, by=[F.name(took_it[2]) + " " + F.sname(took_it[3])], s=round(took_it[1] - s_, 1))
    if kds:
        # 3. every knockdown on him: could a prevention have been on him?
        for k, src, kname in F.kds_on(a, t0, t1):
            c = next((x for x in A_.get(a, ()) if x[0] == src and x[3] is not None and x[2] <= k <= x[3] + .6 and kd_skill(F.sdata(x[1]))), None)
            pu = on_since(src, c[2] if c else k) if src in foes else None      # since when the player who knocked him down had been on him
            start = min([x for x in (c[2] if c else None, pu) if x is not None], default=None)
            ch, far = [], []
            if start is not None:
                for h in mates:
                    sk = [(sid, F.sdata(sid)) for sid in (m.A[h].get("bar") or []) if sid and tname(F, sid) in group(3)
                          and ((h == a and (tag_of(F, sid)["on"].get("stops disables") == "self" or can_self(F.sdata(sid)))) or (h != a and tag_of(F, sid)["on"].get("stops disables") != "self"))]
                    if not sk or not F.alive(h, k): continue
                    best, reach = None, h == a
                    for sid, sd in sk:
                        rk, _usual = _rank_of(E, h, sd)
                        if rk is None: continue
                        lo = max(start + REACT_S, k - _rule_val(sd, "Duration", rk) + cast_s(sd))      # cast no earlier than would still hold at the knockdown
                        u = lo
                        while u <= k - cast_s(sd) + 1e-6:
                            reach = reach or _far(F.dist(h, a, u)) <= CAST_R
                            u += .5
                        x = _first_free(E, h, a, [(sid, sd)], lo, k - cast_s(sd), k)
                        if x is not None and (best is None or x[0] < best[0]): best = x
                    if best is not None: ch.append({"by": F.name(h), "id": h, "skills": best[1], "at": round(best[0] - k, 1), **({"self": True} if h == a else {})})
                    elif not reach: far.append(F.name(h))
            row(k, "fault" if ch else "context", "knocked down", skill=kname, by=[F.name(src)] if src in m.PL else [], instant=start is None, chances=ch, out_of_reach=far, cost_s=KD_S)
            if c is None and src in foes: row(k, "their good", "knockdown landed", skill=kname, by=[F.name(src)], cost_s=KD_S)
        for c in A_.get(a, ()):                         # a knockdown skill that finished on him with a prevention on him, and no knockdown
            by, sid, cs, ce, how = c
            if by not in foes or how != "finished" or not (t0 <= cs <= t1) or not kd_skill(F.sdata(sid)) or F.kds_on(a, cs, ce + .6): continue
            up = next((x for x in _fx(E).get(a, ()) if x[2] in group(3) and x[0] <= ce <= x[1]), None)
            if up is not None: row(ce, "good", "prevented", skill=tname(F, sid), of=m.roles[by], by=[(F.name(up[3]) + " " if up[3] in m.PL else "") + up[2]])
    if ATT is not None:
        # 4. a prot ahead of a burst on him (the kill attempts he lived through)
        for r in ATT or ():
            if r["id"] != a or r["tm"] == tm or not (t0 <= r["t"] <= t1) or r["killed"]: continue
            pr = [n_.replace(" PvP", "") for n_ in r["prots_up"]] + [n_.replace(" PvP", "") for n_, d_, o_ in r["prots_cast"] if o_ == "finished" and d_ <= CHANCE_S]
            if pr: row(r["t"], "good", "prot ahead", skills=sorted(set(pr)), by=sorted(set(r.get("prots_by") or [])), dmg=r["dmg"])


def flag_saves(E, ATT=None):
    """Saving a flag run (round 2, the specification's 3.1; R-910, R-922): for every carry of a flag that is a run (`Moments.flag_lives`: SERIOUS_CARRY_S or
    longer, from the pickup to the capture or the put-down), what was done to slow its runner and what his team and he did about it, each a row at its
    second. The unit is seconds of flag time (`cost_s`), never a kill. A record beside the plays: no play reads it.

    `side` says whose entry a row is: "fault", "count" and "good" are the runner's team's; "their good" is the other team's (R-912: each team's own
    entry); "context" is neither. A "count" is a thing the runner's team had ready and did not do that is counted and is no fault (R-942). The kinds:
      not interrupted   a skill begun on the runner that landed, with an interrupt of his team ready, in range and with time to react (Rule 1; the test
                        of a spike skill's chance, `attempts`): `what` is "snare" (the list of snares on our runner, R-727; a player's Pin Down is on it,
                        R-922), "knockdown" (a skill that knocks down), or "spell" (a spell on the lists of skills worth interrupting: Energy Surge).
                        `by` names every interrupt that could have stopped it; `self` where the runner's own is among them (R-922: his fault);
                        `tried` where one was thrown and missed. A snare or a knockdown not interrupted is a fault (R-942), and only where the Cripple, the
                        hex or the knockdown came of it; `cost_s` is the whole of what it let through. A spell is a count, not a fault (R-942: "the
                        snares/kds are runner's fault, but the other should be a count").
      interrupted       good: a skill aimed at the runner was interrupted, or the runner himself stopped a skill of a player who is on him (Rapid Fire:
                        one the push record has on him, `Moments.flag_pushes`, its backline monks left out, or who landed something on him in the
                        PUSHFLAG_GAP_S before).
      slowed            every stretch he was Crippled or under a slowing hex (the effects record names the skill and the caster; a Cripple whose
                        caster is no player is an archer's Pin Down, R-909: no interrupt chance, read from the outcome). `removed`: the removal of
                        group 2 that took it off, and how long after it began. `others`: removals cast on him meanwhile that took something else,
                        where the record shows what (R-922: no fault of that monk's). `chances`: each team mate, and the runner himself, who had a
                        removal for it ready and was free to cast it (`_free_to`), with the first moment (`at`, seconds from the start), what he
                        cast for somebody else between that moment and the removal (`then`), and how long the runner stayed slowed after it
                        (`after_s`). A fault where a chance was there and no removal took it (it ran its length, or the run ended with it on him).
                        Where a removal did take it after a chance, the row holds `wait_s`, the seconds from the first chance to the removal
                        landing, and `slower_pct`, how much slower that is than the usual wait in per cent (`usual_wait()`: 2.1 s; under nought,
                        quicker). It is late, and a fault (`late`; R-922: "a removal that was ready and came late is a fault"), where it is more
                        than 50% slower than usual (R-941: "50% slower than the usual removal is late (e.g. in this case it would be 3.15s and we can
                        say fault that removal is 50%, 86%, etc. slower than usual removal)"); else context. `cost_s`: the flag time the stretch cost
                        at his speed.
      removed           good: a Cripple or slowing hex taken off with nobody free to do it sooner.
      knocked down      every knockdown on him: `chances`, each team mate (and he himself) with a prevention of group 3 ready, in reach and free to
                        cast it so that it would still have been on him at the knockdown, from when a pusher who carries a knockdown is on him
                        (his hits and skills on him with no break of PUSHFLAG_GAP_S) or from the knockdown skill's cast, whichever is earlier; `out_of_reach`, the carriers who never came
                        in reach in those seconds (R-922: no fault for the cast; where he could have stood is round 3's, R-923); `instant`, a
                        knockdown with no cast and no pusher on him ("Coward!"): no chance is read. `cost_s` its length.
      prevented         good: a knockdown skill finished on him with a prevention of group 3 on him, and he stayed up.
      prot ahead        good: a kill attempt on him that he lived through with a prot on him at its first big hit or landed in the seconds a chance
                        is looked for (Guardian, Aura of Faith).
      snare landed, knockdown landed, interrupt landed    their good: the other team's entry for the same events.
    `died`: the runner died within SAVE_DEATH_S of the row (a death fed by the chance)."""
    from common import CAST_R, SERIOUS_CARRY_S, PUSHFLAG_GAP_S
    from forensics import can_self
    F, m, M = E.F, E.m, E.M
    out = []
    deaths = _slow_ctx(E)[0]
    for L in M.flag_lives():
        tm = L["team"]
        if tm not in (1, 2): continue
        for j, (a, p0, _p1) in enumerate(L["carries"]):
            t0, t1 = max(p0, 0), M.carry_end(L, j)[0]
            if t1 - max(p0, 0) < SERIOUS_CARRY_S or t1 <= 0: continue
            run = [round(t0, 1), round(t1, 1)]
            def row(t, side, kind, **kw):
                out.append({"t": round(t, 1), "tm": tm, "team": m.tag[tm], "foe": m.tag[3 - tm], "id": a, "who": m.roles[a], "run": run, "side": side, "kind": kind,
                            "died": any(t <= d <= t + SAVE_DEATH_S for d in deaths.get(a, ())), **kw})
            _slow_rows(E, a, tm, t0, t1, row, ATT if ATT is not None else ())
    return sorted(out, key=lambda r: (r["t"], r["kind"]))


def landed_on_runner(M, a, t0, t1):
    """Every snare and knockdown of the other team that landed on the runner a from t0 to t1, in time order (round 11, item 5; R-1193: where each landed is stored, and
    nothing else: no sign of what it hurt, R-288 is retired). Landed means it was on him: a Cripple or a slowing hex in the effects record from the second it
    began (`_slows`, the skills `flag_saves` reads), a knockdown in the knockdown record. Checked against the raw record (R-707): every knockdown on a carrier
    that the samples reach is there as the model knocked down, and a runner walking before a Cripple walks at less than half his pace under it.
    Each: {t, what ("snare" / "knockdown"), skill, on, landed_by (the player; None for an NPC), landed_by_kind, lasted_s (a snare's length on him; None for a
    knockdown or an end not recorded), place, side ("own" / "their" / None), at_stand (the stand or the greater stand area, as the hall is labelled),
    to_stand (walked distance from there to the stand; None where it cannot be walked or he was not seen)}."""
    m, tm = M.m, M.m.team(a)
    out = []
    def row(t, what, skill, by, lasted=None):
        if by in m.PL and m.team(by) == tm: return                     # his own team's (a trap of his own, a skill's own cost) is not the other team's
        u = min(max(int(t), 0), M.T)
        pos = M.P[a][u]
        k, s = M.place_at(a, u) if pos and M.hall is not None else (None, None)
        w = M.hall.walk(pos, M.hall.stand) if pos and M.hall is not None else None
        npc = m.A[by].get("npc") if isinstance(by, int) and by not in m.PL and by < len(m.A) else None
        out.append({"t": round(t, 1), "what": what, "skill": skill, "on": a, "landed_by": by if by in m.PL else None,
                    "landed_by_kind": "player" if by in m.PL else npc or "not named in the record", "lasted_s": lasted, "place": k,
                    "side": None if s is None else "own" if s == M.st.side.get(tm) else "their", "at_stand": None if k is None else k in ("stand", "greater stand"), "to_stand": w})
    name = lambda i: str(m.sk(i)).replace(" (PvP)", "").replace(" PvP", "") if i else None
    for e in m.o.get("effects") or []:
        if e[5] != a or e[0] is None or not (t0 <= e[0] / 10 <= t1): continue
        if (e[2] == "c" and e[7] == "crippled") or (e[2] == "h" and e[3] and _slows(name(e[3]))):
            row(e[0] / 10, "snare", name(e[3]) or "Crippled", e[4], round((e[1] - e[0]) / 10, 1) if e[1] is not None else None)
    for k in m.o.get("knockdowns") or []:
        if k[2] == a and k[0] is not None and t0 <= k[0] / 10 <= t1: row(k[0] / 10, "knockdown", name(k[3]), k[1])
    return sorted(out, key=lambda r: (r["t"], r["what"]))


ESCAPE_ANSWERS = ("collapsed on", "met by a full collapse")     # the answers of a split's own play that are a collapse on it (`jobs.split_plays`, R-428, R-429, R-508)


def escapes(E, P):
    """Escapes from a collapse (round 2, the specification's 3.4; R-909): for each player of a split, over the play in which his split is collapsed on (the
    split's own play among the plays `P` whose answer is "collapsed on" or "met by a full collapse": from the collapse being told to the end of that
    stretch of the split, ENGINE_NOTES 13), what was done to slow him and what his team and he did about it. `flag_saves`' reading on a new unit
    (`_slow_rows`), its rows and their `side` the same, without the knockdowns and the prot ahead:
      not interrupted   (a) a snare begun on him that landed, with an interrupt of his team ready, in range and in time. A fault.
      slowed            (b) every stretch he was Crippled or under a slowing hex, with the removal that took it, each team mate (and he) who had a
                        removal ready and was free, and how late it came (R-941's form). (c) `archer`: Crippled by an archer's Pin Down while leaving
                        (the caster no player): said from the outcome, no interrupt chance and no dodge (R-909).
      interrupted, removed                       good: the split's team's.
      snare landed, interrupt landed             their good: the defenders' entry for the same events (each team's own, R-912).
    `cost_s`: the seconds of his escape a stretch cost at his speed. `died`: he died within SAVE_DEATH_S of the row (a death fed by it). Each row names
    its play (`play`), the collapse's span (`collapse`), whether the whole team turned on it (`full`), who came (`came`: the defenders' play of the same
    stretch) and the split's players (`split`). A record beside the plays: no play reads it. The plays must be given; a split play whose player the
    replay cannot name stops the reading (R-460)."""
    if P is None: raise ValueError("escapes: the plays are needed (the split plays that are collapsed on), R-460")
    m, M = E.m, E.M
    deaths = _slow_ctx(E)[0]
    out, seen = [], set()
    for p in P:
        if p.get("play") != "split" or p.get("side") != "attacker" or p.get("answer") not in ESCAPE_ANSWERS: continue
        tm, t0, t1 = p["tm"], p["t0"], min(p["t1"], M.T)
        ids = []
        for r_ in p["who"]:
            if (m.tag[tm], r_) not in E.agent: raise KeyError(f"escapes: {m.tag[tm]}'s {r_!r} of the split play at {t0} s is no player of the replay (R-460)")
            ids.append(E.agent[(m.tag[tm], r_)])
        d_ = next((q for q in P if q.get("play") == "split" and q.get("side") == "defender" and q["tm"] == 3 - tm and q["t0"] == p["t0"] and q.get("call") in ("collapse", "full collapse")), None)
        for a in ids:
            def row(t, side, kind, **kw):
                if (a, round(t, 1), kind, kw.get("skill")) in seen: return        # two stretches of one split overlap by the seconds a play runs on after its phase
                seen.add((a, round(t, 1), kind, kw.get("skill")))
                out.append({"t": round(t, 1), "tm": tm, "team": m.tag[tm], "foe": m.tag[3 - tm], "id": a, "who": m.roles[a], "play": p.get("id"), "collapse": [t0, t1],
                            "full": p["answer"] == "met by a full collapse", "came": list(d_["who"]) if d_ is not None else [], "split": list(p["who"]), "side": side, "kind": kind,
                            "died": any(t <= d <= t + SAVE_DEATH_S for d in deaths.get(a, ())), **kw})
            _slow_rows(E, a, tm, t0, t1, row, None, kds=False, whats=("snare",))
    return sorted(out, key=lambda r: (r["t"], r["kind"]))


def say_escape(r):
    """One row of `escapes` in a sentence, for the check of the reading (the report's words are the Sentences lane's)."""
    return say_save(r).replace(" (the runner)", " (himself)")


NPC_KINDS = {"archer": "archer", "knight": "knight", "bodyguard": "Bodyguard", "guild_lord": "Guild Lord", "footman": "footman"}


def _npc_on(E):
    """Every hit of an NPC on a player of the other team, in the replay's damage rows: [(second, NPC agent, player, amount)], built once."""
    if getattr(E, "_npcon", None) is None:
        m, pl, L = E.m, set(E.m.PL), []
        for r in m.o["ev"]:
            if r[0] is None or r[1] != "dm" or not isinstance(r[2], int) or not isinstance(r[3], int) or max(r[2], r[3]) >= len(m.A) or r[2] in pl or r[3] not in pl: continue
            n = r[5] if len(r) > 5 and isinstance(r[5], (int, float)) else 0
            if n > 0 and hall_npc(m.A[r[2]]) and m.A[r[2]].get("team") not in (None, m.team(r[3])): L.append((r[0] / 10, r[2], r[3], n))
        E._npcon = sorted(L)
    return E._npcon


def split_targets(E, P, ATT):
    """Target choice on the split (round 2, the specification's 3.4; R-909, R-702, R-709): one row for each play of a split, the split's own
    (`side` "attacker") and its defenders' ("defender"), over the play. A record beside the plays: no play reads it.
      attempts   each kill attempt the play's players' team made on an enemy player the play met, inside the play, against the play's job
                 (`objective`, attempt by attempt in place of over the play): `on` the target, `line` ("backline monk", "frontline", "midline"),
                 `killed`, `i` its place in the attempts record, and `right`: on a job to kill, was he a backline monk (R-702: "killing, monks over
                 warriors"; `dmg_on_front`'s reading); on a job to hold or survive there is no kill to choose and `right` is None, as it is where the
                 job gives no right target (NPCs to take, the main fight to gain at). `wrong`: the attempts on a job to kill whose target stood in
                 their frontline while a backline monk of theirs was among the enemy the play met (the catalogue's "frontline over monks when trying
                 to kill"); an attempt on their midline is neither right nor wrong by the ruling.
      npcs       the split's own play alone: every enemy NPC its players damaged inside the play, in the order the damage went in (`first`), by kind
                 (archer, knight, Bodyguard, Guild Lord, footman, or "no kind" where gvg.report gives none), with the damage (hits and degen; the
                 Guild Lord's is gvg.report's own Lord record, R-632), who dealt it and the NPC's death (`died`, the second, where it fell inside
                 the play). No verdict on the order (the specification: none until he rules one).
      npc_taken  the split's own play on a job to hold, survive or keep defenders busy (`objective` "defence": not to take NPCs): the damage their
                 NPCs did to its players inside the play, by kind and by player, and `deaths`: each of those players who died inside the play with
                 NPC damage on him in the SAVE_DEATH_S before (the amount, and the share of all hits on him in those seconds). `fault` where it fed
                 a death (the specification's 3.4).
    The plays and the attempts must be given (R-460)."""
    if P is None or ATT is None: raise ValueError("split_targets: the plays and the kill attempts are needed, R-460")
    m, M = E.m, E.M
    deaths = _slow_ctx(E)[0]
    line = lambda b: "backline monk" if b in E.monk else "frontline" if E.line(m, b) == "frontline" else "midline"
    kind_of = lambda z: NPC_KINDS.get(m.A[z].get("npc"), "no kind")
    out = []
    for p in P:
        if p.get("play") != "split" or p.get("side") not in ("attacker", "defender"): continue
        x = E.players(p)
        if x is None: continue                             # shorter than EXEC_MIN_S: no execution is read on it
        X, Y, t0, t1 = x
        Xs, Ys, tm, obj = set(X), set(Y), p["tm"], objective(p)
        monk_met = any(b in E.monk for b in Ys)
        att = []
        for i, r in enumerate(ATT):
            if r["tm"] != tm or r["id"] not in Ys or not (t0 <= r["t"] <= t1): continue
            ln = line(r["id"])
            att.append({"t": r["t"], "i": i, "on": r["target"], "line": ln, "killed": bool(r["killed"]), "right": (ln == "backline monk") if obj == "offence" else None,
                        "wrong": obj == "offence" and ln == "frontline" and monk_met})
        row = {"play": p.get("id"), "t": [t0, t1], "tm": tm, "team": m.tag[tm], "foe": m.tag[3 - tm], "side": p["side"], "job": p["job"], "objective": obj, "who": list(p.get("who") or ()),
               "monk_met": monk_met, "attempts": att}
        if p["side"] == "attacker":
            N = {}
            def add(u, a, z, n):
                if a not in Xs or not (t0 <= u <= t1): return
                g = N.setdefault(z, {"kind": kind_of(z), "first": round(u, 1), "last": round(u, 1), "dmg": 0, "by": collections.Counter()})
                g["first"], g["last"] = min(g["first"], round(u, 1)), max(g["last"], round(u, 1)); g["dmg"] += n; g["by"][m.roles[a]] += n
            lords = {z for z, ag in enumerate(m.A) if ag.get("npc") == "guild_lord" and ag.get("team") == 3 - tm}
            for u, a, z, n in E._cut(E.dm_npc, t0, t1) + E._cut(E.dg_npc, t0, t1):
                if z not in lords: add(u, a, z, n)
            lz = min(lords) if lords else "lord"
            for u, a, v in M.lord_record().hits(3 - tm):
                if v and a in Xs and t0 <= u <= t1:
                    g = N.setdefault(lz, {"kind": "Guild Lord", "first": round(u, 1), "last": round(u, 1), "dmg": 0, "by": collections.Counter()})
                    g["first"], g["last"] = min(g["first"], round(u, 1)), max(g["last"], round(u, 1)); g["dmg"] += v; g["by"][m.roles[a]] += v
            row["npcs"] = [{"kind": g["kind"], "id": z, "first": g["first"], "last": g["last"], "dmg": round(g["dmg"]), "by": [r_ for r_, _n in g["by"].most_common()],
                            "died": (lambda td: round(td, 1) if td is not None and t0 <= td <= t1 else None)(M.st.npc_dead.get(z))} for z, g in sorted(N.items(), key=lambda kv: (kv[1]["first"], str(kv[0])))]
            if obj == "defence":
                by_kind, on, fed = collections.Counter(), collections.Counter(), []
                for u, z, a, n in _npc_on(E):
                    if a in Xs and t0 <= u <= t1: by_kind[kind_of(z)] += n; on[a] += n
                for a in X:
                    for td in deaths.get(a, ()):
                        if not (t0 <= td <= t1): continue
                        nd = sum(n for u, z, b, n in _npc_on(E) if b == a and td - SAVE_DEATH_S <= u <= td)
                        if nd <= 0: continue
                        pd = sum(n for u, b, tg, n in E._cut(E.dm, td - SAVE_DEATH_S, td) if tg == a)
                        fed.append({"who": m.roles[a], "id": a, "t": round(td, 1), "npc_dmg": round(nd), "share": round(nd / (nd + pd), 2)})
                row["npc_taken"] = {"dmg": round(sum(by_kind.values())), "by_kind": {k: round(v) for k, v in sorted(by_kind.items())}, "on": [{"who": m.roles[a], "id": a, "dmg": round(n)} for a, n in on.most_common()],
                                    "deaths": fed, "fault": bool(fed)}
        out.append(row)
    return sorted(out, key=lambda r: (r["t"][0], r["tm"], r["side"]))


def say_targets(r):
    """One row of `split_targets` in a sentence, for the check of the reading (the report's words are the Sentences lane's)."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    s = f"{clk(r['t'][0])} to {clk(r['t'][1])} {r['team']} ({'the split' if r['side'] == 'attacker' else 'defending the split'}: {', '.join(r['who']) or 'nobody named'}). Job: {r['job']}"
    s += {"offence": " (to kill: a backline monk is the right target).", "defence": " (to hold: no kill to choose).", None: " (the job gives no right target)."}[r["objective"]]
    if r["attempts"]:
        s += " Kill attempts: " + "; ".join(f"{clk(a['t'])} on {r['foe']}'s {a['on']} ({a['line']}" + (", right" if a["right"] else ", the frontline with a monk of theirs there: wrong" if a["wrong"] else "") + (", killed)" if a["killed"] else ")") for a in r["attempts"]) + "."
    else: s += " No kill attempt."
    if r.get("npcs"): s += " NPCs, in the order the damage went in: " + "; ".join(f"{n['kind']} from {clk(n['first'])}, {n['dmg']} by {', '.join(n['by'])}" + (f", dead at {clk(n['died'])}" if n["died"] is not None else "") for n in r["npcs"]) + "."
    g = r.get("npc_taken")
    if g and g["dmg"]:
        s += f" NPC damage taken against the job: {g['dmg']} (" + ", ".join(f"{k} {v}" for k, v in g["by_kind"].items()) + "), on " + ", ".join(f"{o['who']} {o['dmg']}" for o in g["on"]) + "."
        for d in g["deaths"]: s += f" Fault: it fed {d['who']}'s death at {clk(d['t'])}: {d['npc_dmg']} from NPCs in the 10 s before, {round(d['share'] * 100)}% of the hits on him."
    return s


NPC_BALL = ("knight", "footman")                     # R-1200: a ball needs one of these; an archer with an archer or the Bodyguard with the Guild Lord cannot be balled
NPC_BALL_GAP_S = 8                                  # a Dervish's swings on NPCs no further apart than this are told as one stretch (round 11, item 4: the count's own joining, no verdict in it)


def npc_swings(E):
    """Every swing of a Dervish (primary; R-995, R-1201: Dervishes only) at an enemy NPC or landing on one: an attack's start and the finish that follows it, with
    the enemy NPCs his damage rows landed on within a tenth of the finish. Read from the raw rows, not `dm_npc`: a hit of 0 is a hit. [{a, t, t1, aim (kind), hit {NPC: damage}}]"""
    if getattr(E, "_npcsw", None) is None:
        m, out = E.m, []
        D = {a for a in m.PL if m.A[a].get("p") == "Dervish"}
        foe = lambda a, z: isinstance(z, int) and z < len(m.A) and m.A[z].get("npc") in NPC_KINDS and m.A[z].get("team") not in (None, m.team(a))
        atk, rows = collections.defaultdict(list), collections.defaultdict(list)
        for r in m.o["ev"]:
            if r[0] is None or r[2] not in D or r[0] / 10 >= E.M.over: continue
            if r[1] in ("at", "af", "as"): atk[r[2]].append(r)
            elif r[1] == "dm" and foe(r[2], r[3]): rows[r[2]].append((r[0], r[3], r[5] if len(r) > 5 and isinstance(r[5], (int, float)) else 0))
        for a in sorted(D):
            L, R = sorted(atk[a], key=lambda r: r[0]), sorted(rows[a])
            ts = [r[0] for r in R]
            for r, e in zip(L, L[1:]):
                if r[1] != "at" or e[1] != "af": continue
                hit = collections.defaultdict(float)
                for _u, z, n in R[bisect.bisect_left(ts, e[0] - 1):bisect.bisect_right(ts, e[0] + 1)]: hit[z] += n
                aim = m.A[r[3]]["npc"] if foe(a, r[3]) else None
                if hit or aim: out.append({"a": a, "t": r[0] / 10, "t1": e[0] / 10, "aim": aim, "hit": dict(hit)})
        E._npcsw = out
    return E._npcsw


def npc_balls(E, who=None, t0=None, t1=None):
    """NPCs balled by a Dervish (round 11, item 4; R-1200: "Balled means 'more than 1'"): one row for each stretch of his swings on NPCs in which he was on a knight
    or a footman; of the players `who` alone, and of the swings finished inside t0 to t1 alone, where they are given. A record: no play reads it.
      on         by kind, the swings that landed on a knight or a footman (the kind he aimed at where it is one of the two, else the knight's where one was
                 hit): `n`, and `ball` of them, those that landed on two NPCs or more
      n, ball    the same over both kinds; `with`: the balls by what they landed on ("2 knight", "archer + footman")
      dmg        what the swings in `n` landed on NPCs, and `ball_dmg` of it by the balls (gvg.report's amounts)
      missed     swings aimed at a knight or a footman that landed on no NPC (a miss, a block, Blind): kept apart, no failure to ball
      left_out   the stretch's other swings on NPCs (archers, the Bodyguard, the Guild Lord, with no knight or footman hit): cannot be balled, never counted against him
    The limit is permanent: the replays hold no place for any NPC, so no row says that a swing on one NPC could have hit a second. Good play (the most damage by
    balling) is read from the share of the balls and their damage against the usual for the kind; no line between good and bad is set here (R-465)."""
    m, kind, out = E.m, (lambda z: E.m.A[z]["npc"]), []
    by = collections.defaultdict(list)
    for s in npc_swings(E): by[s["a"]].append(s)
    for a, L in by.items():
        if who is not None and a not in who: continue
        S = []
        for s in L:
            if S and s["t"] - S[-1][-1]["t1"] <= NPC_BALL_GAP_S: S[-1].append(s)
            else: S.append([s])
        for G in S:
            G = [s for s in G if (t0 is None or s["t1"] >= t0) and (t1 is None or s["t1"] <= t1)]
            on, wth, n, ball, dmg, bdmg, missed, left = {}, collections.Counter(), 0, 0, 0.0, 0.0, 0, 0
            for s in G:
                ks = sorted(kind(z) for z in s["hit"])
                got = [k for k in NPC_BALL if k in ks]
                if not got:
                    if not ks and s["aim"] in NPC_BALL: missed += 1
                    else: left += 1
                    continue
                k, v = s["aim"] if s["aim"] in got else got[0], sum(s["hit"].values())
                g = on.setdefault(k, {"n": 0, "ball": 0}); g["n"] += 1; n += 1; dmg += v
                if len(ks) >= 2:
                    g["ball"] += 1; ball += 1; bdmg += v
                    wth[" + ".join((f"{c} " if c > 1 else "") + NPC_KINDS[q] for q, c in sorted(collections.Counter(ks).items()))] += 1
            if not n: continue                             # no knight or footman hit: nothing that could be balled, not judged
            out.append({"t": [round(G[0]["t"], 1), round(G[-1]["t1"], 1)], "tm": m.team(a), "team": m.tag[m.team(a)], "who": m.roles[a], "id": a, "n": n, "ball": ball, "on": on,
                        "with": dict(wth.most_common()), "dmg": round(dmg), "ball_dmg": round(bdmg), "missed": missed, "left_out": left})
    return sorted(out, key=lambda r: (r["t"][0], r["id"]))


def say_npc_balls(r):
    """One row of `npc_balls` in a sentence, for the check of the reading (the report's words are the Sentences lane's)."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    s = (f"{clk(r['t'][0])} to {clk(r['t'][1])} {r['team']}'s {r['who']} on " + " and ".join(f"{'footmen' if k == 'footman' else 'knights'} ({g['ball']} of {g['n']} swings hit two NPCs or more)" for k, g in r["on"].items())
         + f": {r['ball_dmg']} of his {r['dmg']} damage came from balls")
    if r["with"]: s += " (" + ", ".join(f"{k}: {v}" for k, v in r["with"].items()) + ")"
    if r["missed"]: s += f"; {r['missed']} more landed on nothing"
    if r["left_out"]: s += f"; {r['left_out']} on NPCs that cannot be balled, left out"
    return s + "."


def _push_spans(E, P):
    """Every span a runner is pushed over, [(the runner, from, to, the push records inside)]: the play "flagger pushed" among the plays `P`, which runs to
    the end of that flag and holds every push record on it (`Moments.flag_pushes`); a push record no play took is its own span. A play that holds no
    record stops the reading (R-460)."""
    m = E.m
    pushes = collections.defaultdict(list)                 # flagger -> the push records on him
    for r in E.M.flag_pushes(): pushes[r["flagger"]].append(r)
    spans, taken = [], set()
    for q in P or ():
        if q.get("play") != "flagger pushed": continue
        # the records the play tells (`pushes`: flagger, from, to; `jobs.push_plays`), by flagger: a play on one flag may hold pushes on two of its carriers
        # (HC v Men: the Mes/A going back for it at 20:06, the Stand Mes carrying it at 21:34)
        by = collections.defaultdict(list)
        for role, t, t1 in q.get("pushes") or ():
            a = next((b for b in pushes if m.team(b) == q["tm"] and m.roles[b] == role), None)
            r = next((r for r in pushes.get(a, ()) if r["t"] == t and r["t1"] == t1), None)
            if r is None or id(r) in taken: raise ValueError(f"runner_pushed: the play of {q['who'][0]} pushed at {q['t0']} s names a push record of {role} at {t} s that is {'missing' if r is None else 'told twice'} (R-460)")
            by[a].append(r); taken.add(id(r))
        if not by: raise ValueError(f"runner_pushed: the play of {q['who'][0]} pushed at {q['t0']} s holds no push record (R-460)")
        for a, rs in by.items():                                  # the play's flagger from the play's start; a later carrier from his own first push
            t0 = min(q["t0"], rs[0]["t"]) if m.roles[a] == q["who"][0] else min(r["t"] for r in rs)
            spans.append((a, t0, max(q["t1"], max(r["t1"] for r in rs)), rs))
    spans += [(a, r["t"], r["t1"], [r]) for a, rows in pushes.items() for r in rows if id(r) not in taken]
    return sorted(spans, key=lambda x: (x[1], x[0]))


def _pushers(E, a, t0, t1, rs):
    """Who is pushing runner a over the span t0 to t1 with the push records rs: (stretch, acts_by, pushing), `pushing(u)` the enemy players pushing him at
    second u: those a push record names at that second (its backline monks left out), and any enemy but a backline monk who hit him or began a skill on
    him in the PUSHFLAG_GAP_S before (read on a grid of half a second)."""
    from common import PUSHFLAG_GAP_S
    m, F = E.m, E.F
    foes = set(F.players(3 - m.team(a)))
    stretch = [(r["t"], r["t1"], [b for b in r["ids"] if b not in E.monk] or list(r["ids"])) for r in rs]
    acts_by = collections.defaultdict(list)       # each enemy's hits and skills begun on the runner
    for u, b, tg_, _n in E.dm:
        if tg_ == a and b in foes and t0 - PUSHFLAG_GAP_S <= u <= t1: acts_by[b].append(u)
    for c in aimed(E).get(a, ()):
        if c[0] in foes and t0 - PUSHFLAG_GAP_S <= c[2] <= t1: acts_by[c[0]].append(c[2])
    _pa = {}
    def pushing(u):                                # who is pushing him at u
        k = round(u * 2)
        if k not in _pa:
            _pa[k] = sorted({b for s_, e_, I in stretch if s_ <= u <= e_ for b in I} | {b for b, L in acts_by.items() if b not in E.monk and any(u - PUSHFLAG_GAP_S <= v <= u for v in L)})
        return _pa[k]
    return stretch, acts_by, pushing


def _split_defended(E, a, t0, t1, rs, P=None):
    """R-530 on a push span (round 10, item 10): players who stay on after the flag has gone (or die there) are a split whose defender carries his flag,
    not a push on him; players who come for a flagger already on his run and leave with him, or once he has gone, are the push.
    Returns the reading of the span: {run, run_from, pickup, gone, pushers: [{who, id, crossed, stays_s, died, before, stays}], main, split_play, split},
    `split` true where either holds (round 11; batch read 21 section 7):
      split_play       the plays `P` tell every pusher (the monks named with them too) as the attackers of a split at the second the push begins, and tell
                       no push on him: the row takes the play's answer (HC v cope 0:20 and 0:32), [from, to] of that split play; else None;
      or a pusher stayed SPLIT_GAP_S after the flag had gone, or died there, whenever he crossed. `main`: their main team is the push, and a main team that
                       has come onto the flagger is the whole team's push (R-573: Men v RACK 1:08), so there only one who was on his ground before his run
                       began, and stays, makes it a split.
    None where the span has no carry of his to read it on (the span stays a push, and its rows say so: `r530` None). Only where the record has no
    put-down for the carry (`Moments.carry_end`, R-460): `end_read`, what the replay shows ended it, or `end_not_known`, what bounds it, the end in `run` being then the latest second it can have run to.
      the run          the runner's carry under the span's first push record when he was carrying, else his next pickup (going back, at his spawn);
                       a carrier who took the flag over from a team mate (`Moments.handed_on`) is on the run begun by the first of those hands; it
                       began at that first runner's set-off (`Moments.run_starts`, the flag life's first run) where one is read, else at his pickup;
      crossed          the first second of the pusher's unbroken stretch on the runner's own ground (`HOME_GROUND`, his side) that holds the pusher's
                       first second there inside the span; a pusher never on that ground in the span crossed for nobody (no test);
      the flag gone    the first second of the carry at which the runner, alive, stands off his own ground; else the carry's end;
      stays            the pusher's unbroken stretch on that ground holding the second the flag had gone runs SPLIT_GAP_S past it, or ends in his death."""
    from common import SPLIT_GAP_S, SPLIT_KINDS, UNCLEAR
    from moments import HOME_GROUND
    M, m = E.M, E.m
    T, tm = M.T, m.team(a)
    own = M.st.side.get(tm)
    if own is None: return None
    r0 = min(rs, key=lambda r: r["t"])
    cs = sorted(((c[1], L, j) for L in M.flag_lives() if L["team"] == tm for j, c in enumerate(L["carries"]) if c[0] == a), key=lambda c: c[0])      # by when each began; two begun on the same tenth of a second stay in the order of the record (e796707f 10:37: the flag passed to and fro, one carry with no put-down recorded on it)
    if r0["doing"] == "carrying": c = next((c for c in cs if c[0] - 1 <= r0["t"] <= M.carry_end(c[1], c[2])[0] + 1), None)
    else: c = next((c for c in cs if c[0] >= r0["t"] - 1), None)
    if c is None: return None
    pk, (ce, how_end) = c[0], M.carry_end(c[1], c[2])
    # the run he is on: a carrier who took the flag over from a team mate (`Moments.handed_on`, the one reading of it) is on the run that began with the
    # first of those hands (HC v Men 21:34: the Stand Mes takes up the Mes/A's flag); a flag taken up again after it was left is a run from there
    cl = [tuple(x[:3]) for x in c[1]["carries"]]
    i = c[2]
    while i > 0 and M.handed_on(cl[i - 1], cl[i]): i -= 1
    rs0 = next((x for x in M.run_starts() if x["tm"] == tm and x["carries"] and tuple(x["carries"][0]) == cl[0]), None) if i == 0 else None
    so = rs0["set_off"] if rs0 is not None else None
    began = so if so is not None else cl[i][1]
    on = lambda b, u: 0 <= u <= T and M.AL[b][u] and M.P[b][u] is not None and (lambda k, s: s == own and k in HOME_GROUND)(*M.place_at(b, u))
    home = lambda u: 0 <= u <= T and M.AL[a][u] and M.P[a][u] is not None and (lambda k, s: s == own and k in HOME_GROUND)(*M.place_at(a, u))
    gone = next((u for u in range(max(int(-(-pk // 1)), 0), min(int(ce), T) + 1) if M.AL[a][u] and M.P[a][u] is not None and not home(u)), int(ce))
    by = []
    for b in sorted({b for r in rs for b in r["ids"] if b not in E.monk} or {b for r in rs for b in r["ids"]}):
        u1 = next((u for u in range(max(int(t0), 0), min(int(t1), T) + 1) if on(b, u)), None)
        if u1 is None:
            by.append({"who": m.roles[b], "id": b, "crossed": None, "stays_s": None, "died": False, "before": False, "stays": False}); continue
        x = u1
        while on(b, x - 1): x -= 1
        st_s, died = None, False
        if on(b, gone):
            y = gone
            while y + 1 <= T and on(b, y + 1) and y - gone < SPLIT_GAP_S: y += 1
            st_s = y - gone
            died = st_s < SPLIT_GAP_S and y + 1 <= T and not M.AL[b][y + 1]
        before = x < began
        by.append({"who": m.roles[b], "id": b, "crossed": x, "stays_s": st_s, "died": died, "before": before, "stays": (st_s or 0) >= SPLIT_GAP_S or died})
    told = any(q.get("play") == "flagger pushed" and q["tm"] == tm and any(list(z) == [m.roles[a], r["t"], r["t1"]] for z in q.get("pushes") or () for r in rs) for q in P or ())
    who = {m.roles[b] for r in rs for b in r["ids"]}
    play = None if told else next(([q["t0"], q["t1"], *([UNCLEAR] if q["play"] == UNCLEAR else [])] for q in P or () if q.get("play") in SPLIT_KINDS and q.get("side") == "attacker" and q["tm"] == 3 - tm and q["t0"] <= r0["t"] <= q["t1"] and who <= set(q["who"])), None)
    main = any(r["main"] for r in rs)
    return {"run": [round(pk, 1), round(ce, 1)], "run_from": round(began, 1), "set_off": so is not None, "pickup": round(pk, 1), "gone": gone, "pushers": by,
            "main": main, "split_play": play, "split": play is not None or any(p["stays"] and (p["before"] or not main) for p in by), **how_end}


SNARE_KINDS = ("snare unused", "snare used")


def snare_chances(E, P):
    """A snare ready and unused (round 2, step 13a; the specification's 3.7; R-916, R-991): the mirror of `flag_saves` and of `escapes`, read for the team
    that holds the snare. A record beside the plays: no play reads it. Two units (`unit`):
      push       a player pushing the other team's runner (`_push_spans`, `_pushers`: the spans and the pushers `runner_pushed` reads), over the push;
      collapse   a defender who came to a collapse on a split (the defenders' play of the same stretch as `escapes` reads; where the plays name none,
                 any player of the defending team), over the collapse, for each player of the split.
    One row for each holder, snare and target over the span, where he had a chance or used it. The snares are round 2's list 7 (`group(7)`: tagged as
    slowing a foe, the catalogue's not-snares left out, less those whose chance the record cannot tell; the conditions of `group_when` are tested). A
    chance is a stretch of the span in which the target is alive and not slowed already (not Crippled, under no slowing hex), the holder is pushing him
    (a push) or came to the collapse, the target is in the skill's reach (`intr_range`: a bow's range, melee reach, cast range, half of it for a skill of
    half range), and the holder could use it: a spell or signet by `_free_to` (the monk's test: ready, hands free, energy, not barred, not under
    pressure), an attack or a stance by its recharge, his hands, his energy, and for an attack not Blinded. A stretch counts where it stood REACT_S or
    longer or he used it.
      snare unused   he had the chance and began no snare of that kind on the target in the whole span. `chances`: [second, how long it stood]; `open_s`
                     their sum; `elsewhere`: he used the skill on another player in a chance (then no fault). A fault where the target got away (`away`:
                     the runner's flag was captured and he did not die on the push; the split player did not die within SAVE_DEATH_S of the collapse);
                     context where he did not.
      snare used     good: he began it on the target. `uses`: [second, seconds after his chance began or None, landed, the seconds it cost the target at
                     his speed]; landed is None where the effects record names no slow of his and holds a condition of no kind and no caster on the
                     target then (Caltrops' Cripple: not recorded, never read as a miss); a stance or enchantment on himself (Harrier's Grasp) has
                     landed where a Cripple of his began on the target while it was on him. `landed`, `cost_s` their sums; `chances` the stretches he
                     left besides (a figure, no fault).
    No cut-off of its own (R-465): the spans, the pushers, the reach and the tests are those of the readings it mirrors. A snare `flag_saves` and
    `escapes` tell as "snare landed" is the same event from the runner's side."""
    if P is None: raise ValueError("snare_chances: the plays are needed (the pushes and the collapses), R-460")
    from common import CAST_R, FIGHT_CLOSE
    F, m, M = E.F, E.m, E.M
    F.casts()
    En, A_, out = m.energy(), aimed(E), []
    deaths = _slow_ctx(E)[0]
    L7 = group(7)
    def snares(b):
        return [(sid, F.sdata(sid), tname(F, sid)) for sid in (m.A[b].get("bar") or []) if sid and tname(F, sid) in L7]
    def reach(b, sd, name, u):
        if tag_of_name(name).get("area") == ["self"]: return MELEE_R          # a stance or enchantment on himself that snares by his melee hits (Harrier's Grasp)
        return intr_range(F, b, sd, u) * (.5 if sd.get("range") == "half" else 1)
    def tag_of_name(name): return tags()[name]
    def when_ok(name, b, a, u):
        w = group_when(7, name)
        if w is None: return True
        if w == "moving": return "m" in (_states(m, a, u) or ())
        if w == "bleeding": return F.has(a, "c", "bleeding", u)
        if w == "no Water Magic hex": return not any(e[5] == a and e[2] == "h" and e[0] is not None and e[0] / 10 <= u <= (e[1] / 10 if e[1] is not None else M.T) and e[3] and F.sdata(e[3]).get("attr") == "Water Magic" for e in m.o.get("effects") or [])
        raise ValueError(f"round2_lists.json, group 7: {name!r} has a condition the reading does not know ({w!r})")
    def can(b, a, sid, sd, name, u, end):
        ty = sd.get("type") or ""
        if not F.alive(a, u) or _snare_at(E, a, u) or _far(F.dist(b, a, u)) > reach(b, sd, name, u) or not when_ok(name, b, a, u): return False
        if "Attack" in ty or tag_of_name(name).get("area") == ["self"]:
            return F.ready(b, sid, sd, u, hands=True) and not F.in_aftercast(b, u) and not F.barred(b, "skill", u) and not (En.ok and (En.at(b, u) or {}).get("out") == "yes") \
                and not ("Attack" in ty and F.has(b, "c", "blind", u))
        return _free_to(E, b, a, sid, sd, u, end + cast_s(sd))
    def slowed_by(b, a, lo, hi):
        """The seconds a Cripple or slowing hex that b put on a from lo to hi cost a at his speed; None where none began; "not recorded" where none is
        named and a condition the effects record gives no kind and no caster began on him then (Caltrops' Cripple is written so: R-460, never read as
        a miss)."""
        cost, blank = None, False
        for e in m.o.get("effects") or []:
            if e[5] != a or e[0] is None or not (lo - 1e-6 <= e[0] / 10 <= hi + 1e-6): continue
            if e[2] == "c" and e[7] is None and e[4] is None: blank = True
            if e[4] != b: continue
            if e[2] == "c" and e[7] == "crippled": frac = CRIPPLE_SLOW
            elif e[2] == "h" and e[3] and _slows(tname(F, e[3])): frac = _slow_of(F.sdata(e[3])) or 0
            else: continue
            cost = (cost or 0) + ((e[1] / 10 if e[1] is not None else M.T) - e[0] / 10) * frac
        return ("not recorded" if blank else None) if cost is None else round(cost, 1)
    def until(b, name, sd, x):
        """To when a use at x can slow its target: the cast and an arrow's flight; for a stance or enchantment on himself, as long as it is on him."""
        up = next((f[1] for f in _fx(E).get(b, ()) if f[2] == name and abs(f[0] - x) <= 1), None) if tag_of_name(name).get("area") == ["self"] else None
        return up if up is not None else x + cast_s(sd) + BOW_LAND_S
    done = collections.defaultdict(float)                  # (holder, target, skill, unit) -> read up to this second (two stretches of one split overlap)
    def read(unit, a, tm_a, t0, t1, holders_at, away, extra):
        """Target a of team tm_a over t0 to t1; `holders_at(u)` the enemy players who are on him at u."""
        foes = F.players(3 - tm_a)
        for b in foes:
            for sid, sd, name in snares(b):
                lo = max(t0, done[(b, a, sid, unit)])
                if lo >= t1: continue
                done[(b, a, sid, unit)] = t1
                self_ = tag_of_name(name).get("area") == ["self"]
                used = [u for u in F._use.get((b, sid), ()) if lo <= u <= t1 and b in holders_at(u) and _far(F.dist(b, a, u)) <= FIGHT_CLOSE] if self_ else [c[2] for c in A_.get(a, ()) if c[0] == b and c[1] == sid and lo <= c[2] <= t1]
                other = [] if self_ else [u for u in F._use.get((b, sid), ()) if lo <= u <= t1 and not any(abs(u - v) < .05 for v in used)]
                ch, uses, u = [], [], lo
                while u <= t1 + 1e-6:
                    if b not in holders_at(u) or not can(b, a, sid, sd, name, u, t1): u += .5; continue
                    v = u
                    while v + .5 <= t1 + 1e-6 and b in holders_at(v + .5) and can(b, a, sid, sd, name, v + .5, t1): v += .5
                    use = next((x for x in used if u - 1e-6 <= x <= v + .5), None)
                    if use is not None: uses.append([round(use, 1), round(use - u, 1)])
                    elif v - u >= REACT_S - 1e-6: ch.append([round(u, 1), round(v - u, 1), any(u - 1e-6 <= x <= v + .5 for x in other)])
                    u = v + .5
                uses += [[round(x, 1), None] for x in used if not any(abs(x - y[0]) < .06 for y in uses)]      # used with no chance read (out of the reach read, or on a target slowed already)
                uses.sort()
                if not uses and not ch: continue
                for y in uses: y += (lambda c_: [None if c_ == "not recorded" else c_ is not None, None if c_ == "not recorded" else c_])(slowed_by(b, a, y[0], until(b, name, sd, y[0])) or ("not recorded" if self_ else None))      # a Cripple by his melee hits under Harrier's Grasp names no caster the reading can rely on: not recorded, never a miss
                elsewhere = any(c[2] for c in ch)
                row = {"t": (uses[0][0] if uses else ch[0][0]), "tm": 3 - tm_a, "team": m.tag[3 - tm_a], "foe": m.tag[tm_a], "id": b, "who": m.roles[b], "unit": unit, "span": [round(t0, 1), round(t1, 1)],
                       "on": m.roles[a], "on_id": a, "skill": name, "away": away, "died": any(t0 <= d <= t1 + SAVE_DEATH_S for d in deaths.get(a, ())),
                       "chances": [c[:2] for c in ch], "open_s": round(sum(c[1] for c in ch), 1), **extra}
                if uses: row.update(side="good", kind="snare used", uses=uses, landed=sum(1 for y in uses if y[2]), cost_s=round(sum(y[3] or 0 for y in uses), 1))
                else: row.update(side="fault" if away and not elsewhere else "context", kind="snare unused", elsewhere=elsewhere)
                out.append(row)
    # 1. the players pushing a runner
    lives = [L for L in M.flag_lives() if L["team"] in (1, 2)]
    for a, t0, t1, rs in _push_spans(E, P):
        tm = m.team(a)
        _st, _acts, pushing = _pushers(E, a, t0, t1, rs)
        L = next((L for L in lives if L["team"] == tm and any(c[0] == a and c[1] <= t1 and M.carry_end(L, j)[0] >= t0 for j, c in enumerate(L["carries"]))), None)
        away = L is not None and L["how"] == "captured" and not any(t0 <= d <= t1 for d in deaths.get(a, ()))
        read("push", a, tm, t0, min(t1, M.T), pushing, away, {"flag": None if L is None else L["how"]})
    # 2. the defenders of a collapse, on each player of the split
    for p in P:
        if p.get("play") != "split" or p.get("side") != "attacker" or p.get("answer") not in ESCAPE_ANSWERS: continue
        tm, t0, t1 = p["tm"], p["t0"], min(p["t1"], M.T)
        d_ = next((q for q in P if q.get("play") == "split" and q.get("side") == "defender" and q["tm"] == 3 - tm and q["t0"] == p["t0"] and q.get("call") in ("collapse", "full collapse")), None)
        came = set(F.players(3 - tm))
        if d_ is not None:
            for r_ in d_["who"]:
                if (m.tag[3 - tm], r_) not in E.agent: raise KeyError(f"snare_chances: {m.tag[3 - tm]}'s {r_!r} of the collapse at {t0} s is no player of the replay (R-460)")
            came = {E.agent[(m.tag[3 - tm], r_)] for r_ in d_["who"]}
        for r_ in p["who"]:
            if (m.tag[tm], r_) not in E.agent: raise KeyError(f"snare_chances: {m.tag[tm]}'s {r_!r} of the split play at {t0} s is no player of the replay (R-460)")
            a = E.agent[(m.tag[tm], r_)]
            away = not any(t0 <= d <= t1 + SAVE_DEATH_S for d in deaths.get(a, ()))
            read("collapse", a, tm, t0, t1, lambda u, came=came: came, away, {"play": p.get("id"), "full": p["answer"] == "met by a full collapse", "came_named": d_ is not None})
    return sorted(out, key=lambda r: (r["t"], r["id"], r["skill"], r["on_id"]))


def say_snare(r):
    """One row of `snare_chances` in a sentence, for the check of the reading (the report's words are the Sentences lane's)."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    where = f"pushing {r['foe']}'s {r['on']} {clk(r['span'][0])} to {clk(r['span'][1])}" if r["unit"] == "push" else f"at the collapse on {r['foe']}'s {r['on']} {clk(r['span'][0])} to {clk(r['span'][1])}"
    end = ("His flag went in." if r["away"] else "His flag did not go in." if r["unit"] == "push" else "") if r["unit"] == "push" else ("He got away." if r["away"] else "He died.")
    head = f"{clk(r['t'])} {r['team']}'s {r['who']}, {r['side']} ({where}): "
    left = (f"{len(r['chances'])} chance" + ("s" if len(r["chances"]) != 1 else "") + f" ({r['open_s']:g} s in reach and ready, the first at {clk(r['chances'][0][0])})") if r["chances"] else ""
    if r["kind"] == "snare unused":
        return head + f"{r['skill']} never used on him: {left}" + ("; he used it on another player in one of them" if r["elsewhere"] else "") + ". " + end
    return head + f"{r['skill']} used on him " + ", ".join(clk(y[0]) + (f" ({y[1]:g} s after it was ready)" if y[1] is not None else "") + ("" if y[2] else ", not recorded whether it slowed him" if y[2] is None else ", it did not slow him") for y in r["uses"]) \
        + f": {r['landed']} landed, {r['cost_s']:g} s of his " + ("flag time" if r["unit"] == "push" else "escape") + (f"; besides, {left}" if left else "") + ". " + end


def runner_pushed(E, P=None):
    """The runner pushed, and his speed (round 2, the specification's 3.2; R-910, R-922). A record beside the plays, as `flag_saves` is: no play reads it.
    Every row holds `t`, `tm`, `team`, `foe`, `id` and `who` (the runner), `side` and `kind`; `side` as in `flag_saves` ("fault", "count", "good" are the
    runner's team's entry, "context" nobody's). Four kinds:
      speed      on a run (a carry of SERIOUS_CARRY_S or longer; `run`), one row a skill of group 1 that was ready and not used: his own (`own`) or a boost a
                 team mate casts on him (`by`: the team's). `unused`: his own, ready and never used on a run longer than its recharge, with `could_s`,
                 the seconds of flag time its uses would have saved (each use its length at his rank times how much faster it makes him). `missed`:
                 each stretch he was slowed (Crippled, a slowing hex) or pushed (the push record) in which it was ready, he free to use it, and it
                 was not used: [what, second, seconds into the stretch]. A figure ("count"), and a fault only where he was caught after the chance:
                 pushed, knocked down or killed (`caught`). A team mate's boost is read in those stretches alone, with him in reach.
      defence    on a push on him (`push`: the span of the play "flagger pushed" among the plays `P`, which runs to the end of that flag and holds every
                 push record on it, `pushes`; a push record no play took is read over its own span), each time a defence of his was ready with a use
                 for it: a skill of group 4 that he could cast (`_free_to`) on a player pushing him who is not under it already. A player is pushing
                 him at a second inside a push record he is named in (`Moments.flag_pushes`, the backline monks left out), or, anywhere in the span,
                 where he has hit the runner or begun a skill on him in the PUSHFLAG_GAP_S before (`on`; Weakness and Blind on a pusher who attacks,
                 Steam on one who is Burning), or (`own`) his own stance or self-heal, ready with a pusher's hit or skill on him in the PUSHFLAG_GAP_S
                 before. Read over the whole push, each time it is ready again (R-922). `cast`: he used it, `wait_s` after the chance began; `open_s`:
                 how long the chance stood. Good where he used it; a fault where he used it late or left it for a while: longer than LATE_REMOVAL
                 times the usual wait (`usual_defence_wait`, R-941's form); a chance that closed sooner unused is context.
      help       on a push on him, what his team mates did to the players pushing him (R-922, the catalogue's "No peel"): `by`, each team mate with his
                 hits on them and the skills he finished on them; `kd` and `intr`, the knockdowns and interrupts landed on them: each counted only
                 at a second its target is pushing him (as above), so that the main fight's own trade is not help. Good where there was any; none
                 is the row's fault. `r530`: the span's reading by R-530 (`_split_defended`), None where no carry of his was found to read it on.
      split defended   a push span that the plays tell as a split, or R-530 does, whose defender carries his flag (round 10, item 10; round 11): a pusher
                 stayed on his own ground SPLIT_GAP_S after the flag had gone, or died there (`_split_defended`). One row, "context", with `r530`; no defence
                 or help row is read on it: he was not pushed."""
    import movepower, re
    from common import CAST_R, SERIOUS_CARRY_S, PUSHFLAG_GAP_S, FIGHT_CLOSE, UNCLEAR
    F, m, M = E.F, E.m, E.M
    F.casts()
    En, A_, out = m.energy(), aimed(E), []
    usual = usual_defence_wait()
    deaths = collections.defaultdict(list)
    for e in F.ev:
        if e[1] == "dt": deaths[e[2]].append(e[0] / 10)
    pushes = collections.defaultdict(list)                 # flagger -> the push records on him
    for r in M.flag_pushes(): pushes[r["flagger"]].append(r)
    bar = lambda h: [(sid, F.sdata(sid)) for sid in (m.A[h].get("bar") or []) if sid]
    uses = lambda h, sid, lo, hi: [u for u in F._use.get((h, sid), ()) if lo - 1e-6 <= u <= hi + 1e-6]
    def can(h, sid, sd, u):                                # his own instant or self skill: off recharge, he up and free, not out of energy
        return F.ready(h, sid, sd, u, hands=True) and not F.in_aftercast(h, u) and not F.barred(h, "skill", u) and not (En.ok and (En.at(h, u) or {}).get("out") == "yes")
    def when_ok(n, name, h, a, x, u):
        w = group_when(n, name)
        if w is None: return True
        if w == "enchanted": return any(f[4] == "e" and f[0] <= u <= f[1] for f in _fx(E).get(a, ()))
        if w == "ally in earshot": return any(b != h and F.alive(b, u) and _far(F.dist(h, b, u)) <= FIGHT_CLOSE for b in F.players(m.team(h)))
        if w == "burning": return x is not None and F.has(x, "c", "burning", u)
        raise ValueError(f"round2_lists.json, group {n}: {name!r} has a condition the reading does not know ({w!r})")
    def first(test, lo, hi, step=.5):
        u = lo
        while u <= hi + 1e-6:
            if test(u): return round(u, 1)
            u += step
        return None
    base = lambda a, tm: {"tm": tm, "team": m.tag[tm], "foe": m.tag[3 - tm], "id": a, "who": m.roles[a]}
    # 1. his speed, on every run
    for L in M.flag_lives():
        tm = L["team"]
        if tm not in (1, 2): continue
        mates = F.players(tm)
        for j, (a, p0, _p1) in enumerate(L["carries"]):
            t0, t1 = max(p0, 0), M.carry_end(L, j)[0]
            if t1 - t0 < SERIOUS_CARRY_S or t1 <= 0: continue
            st = []                                        # the stretches he was slowed or pushed on this run
            for e in m.o.get("effects") or []:
                if e[5] != a or e[0] is None or not (t0 <= e[0] / 10 <= t1): continue
                if (e[2] == "c" and e[7] == "crippled") or (e[2] == "h" and e[3] and _slows(tname(F, e[3]))): st.append(("snared", e[0] / 10, min(e[1] / 10 if e[1] is not None else t1, t1)))
            for r in pushes.get(a, ()):
                if r["t"] <= t1 and r["t1"] >= t0: st.append(("pushed", max(r["t"], t0), min(r["t1"], t1)))
            st.sort(key=lambda x: x[1])
            kds = [k[0] for k in F.kds_on(a, t0, t1)]
            def caught(u):                                 # pushed, knocked down or killed after the chance (the specification's test of a fault)
                c = (["pushed"] if any(w == "pushed" and e_ >= u for w, s_, e_ in st) else []) + (["knocked down"] if any(k >= u for k in kds) else []) \
                    + (["died"] if any(u <= d <= t1 + SAVE_DEATH_S for d in deaths.get(a, ())) else [])
                return c
            for h in mates:
                if not F.alive(h, t0) and h != a: continue
                for sid, sd in bar(h):
                    name, tg = tname(F, sid), tag_of(F, sid)
                    if name not in group(1) or tg is None: continue
                    area = set(tg.get("area") or ())
                    if h != a and not (area - {"self"}): continue                  # a team mate's stance is his own
                    reach = (lambda u: True) if h == a else (lambda u, r_=(CAST_R if "target" in area else FIGHT_CLOSE): _far(F.dist(h, a, u)) <= r_)
                    ok = lambda u: reach(u) and can(h, sid, sd, u) and when_ok(1, name, h, a, None, u)
                    missed = []
                    for w, s_, e_ in st:
                        x = first(ok, s_ + REACT_S, e_)
                        if x is not None and not uses(h, sid, x, e_): missed.append([w, round(s_, 1), round(x - s_, 1)])
                    unused, could, t_first = False, None, None
                    if h == a and t1 - t0 > _act(sd.get("recharge")) and not uses(a, sid, t0, t1):
                        t_first = first(ok, t0, t1)
                        if t_first is not None:
                            unused = True
                            pc = re.search(r"(\d+)% faster", (tg.get("what") or "") + " " + (sd.get("desc") or ""))
                            rk, _u = _rank_of(E, a, sd)
                            dur = movepower._duration(sd, rk, None) if rk is not None else None
                            if pc and dur:
                                every, u, could = max(_act(sd.get("recharge")), dur), t_first, 0
                                while u < t1: could += min(dur, t1 - u) * int(pc.group(1)) / 100; u += every
                                could = round(could, 1)
                    if not unused and not missed: continue
                    at = t_first if unused else missed[0][1] + missed[0][2]
                    c = caught(at)
                    out.append({"t": round(at, 1), **base(a, tm), "run": [round(t0, 1), round(t1, 1)], "side": "fault" if c else "count", "kind": "speed", "skill": name, "own": h == a,
                                "by": F.name(h), "unused": unused, "could_s": could, "missed": missed, "caught": c, "died": "died" in c})
    # 2. his defence on the players pushing him, and his team's help, over every play in which he is pushed
    for a, t0, t1, rs in _push_spans(E, P):                # (the runner, from, to, the push records inside)
        tm = m.team(a)
        mates, foes = [h for h in F.players(tm) if h != a], set(F.players(3 - tm))
        stretch, acts_by, pushing = _pushers(E, a, t0, t1, rs)       # who is pushing him at a second
        common = {**base(a, tm), "push": [t0, t1], "pushes": [[x[0], x[1]] for x in stretch], "died": any(t0 <= d <= t1 + SAVE_DEATH_S for d in deaths.get(a, ()))}
        sd_ = _split_defended(E, a, t0, t1, rs, P)         # R-530 (round 10, item 10): the play's split, else a pusher who stays on his ground after the flag has gone, or dies there
        if sd_ is not None and sd_["split"]:               # a split whose defender carries his flag, not a runner pushed: one row, nobody's fault, no defence or help read
            out.append({"t": t0, **common, "side": "context", "kind": UNCLEAR if UNCLEAR in (sd_["split_play"] or ()) else "split defended", "pushers": [p["who"] for p in sd_["pushers"]], "r530": sd_})
            continue
        acts = sorted(u for L in acts_by.values() for u in L)
        on_him = lambda u: any(u - PUSHFLAG_GAP_S <= v < u for v in acts)
        ids = sorted({b for _s, _e, I in stretch for b in I} | {b for b in acts_by if b not in E.monk})
        attacks = {b: any("Attack" in (sd.get("type") or "") for _s, sd in bar(b)) for b in ids}
        for sid, sd in bar(a):
            name, tg = tname(F, sid), tag_of(F, sid)
            if tg is None: continue
            parts, on = set(tg.get("parts") or ()), tg.get("on") or {}
            if name in group(4):
                cond = "weakness" if "Weakness" in (tg.get("what") or "") else "blind" if "Blind" in (tg.get("what") or "") else None
                hex_ = "Hex" in (sd.get("type") or "")
                def target(u, sid=sid, sd=sd, name=name, cond=cond, hex_=hex_):
                    for b in pushing(u):
                        if not F.alive(b, u) or (cond and not attacks[b]) or (hex_ and fx_up(E, b, name, u)) or (cond and not hex_ and F.has(b, "c", cond, u)): continue
                        if when_ok(4, name, a, a, b, u) and _free_to(E, a, b, sid, sd, u, t1 + cast_s(sd)): return b
                    return None
                own = False
            elif ("stops damage" in parts and on.get("stops damage") == "self") or ("heals" in parts and on.get("heals") == "self"):
                target = lambda u, sid=sid, sd=sd: a if on_him(u) and can(a, sid, sd, u) else None
                own = True
            else: continue
            u = t0
            while u <= t1 + 1e-6:
                b = target(u)
                if b is None: u += .5; continue
                v = u
                while v + .5 <= t1 + 1e-6 and target(v + .5) is not None: v += .5
                use = next(iter(uses(a, sid, u, v + .5)), None)
                wait, open_s = (round(use - u, 1) if use is not None else None), round(v - u, 1)
                late = (wait if use is not None else open_s) > LATE_REMOVAL * usual
                if use is not None or open_s >= REACT_S:
                    out.append({"t": round(u, 1), **common, "side": "fault" if late else "good" if use is not None else "context", "kind": "defence", "skill": name, "own": own,
                                "on": None if own else m.roles[b], "cast": use is not None, "wait_s": wait, "open_s": open_s, "late": late})
                u = (use if use is not None else v) + .5
        by = collections.defaultdict(lambda: {"hits": 0, "skills": []})
        for u, s_, tg_, _n in E.dm:
            if s_ in mates and tg_ in foes and t0 <= u <= t1 and tg_ in pushing(u): by[s_]["hits"] += 1
        for c in F._casts:
            if c[0] in mates and c[1] is not None and c[5] in foes and c[4] == "finished" and t0 <= c[2] <= t1 and c[5] in pushing(c[2]): by[c[0]]["skills"].append(tname(F, c[1]))
        kd = sum(1 for b in ids for k in F.kds_on(b, t0, t1) if (k[1] in mates or k[1] == a) and b in pushing(k[0]))
        it = sum(1 for i in m.o.get("interrupts") or [] if i[0] is not None and t0 <= i[0] / 10 <= t1 and i[3] in ids and (i[1] in mates or i[1] == a) and i[3] in pushing(i[0] / 10))
        mine = sum(1 for u, s_, tg_, _n in E.dm if s_ == a and tg_ in foes and t0 <= u <= t1 and tg_ in pushing(u))
        out.append({"t": t0, **common, "side": "good" if by else "fault", "kind": "help", "pushers": [m.roles[b] for b in ids],
                    "by": [{"who": m.roles[h], "id": h, "hits": v["hits"], "skills": sorted(set(v["skills"]))} for h, v in sorted(by.items(), key=lambda x: -x[1]["hits"] - len(x[1]["skills"]))],
                    "kd": kd, "intr": it, "own_hits": mine, "r530": sd_})
    return sorted(out, key=lambda r: (r["t"], r["kind"]))


def say_pushed(r):
    """One row of `runner_pushed` in a sentence, for the check of the reading (the report's words are the Sentences lane's)."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    head = f"{clk(r['t'])} {r['team']}'s {r['who']}, {r['side']}: "
    k = r["kind"]
    if k == "speed":
        return head + (f"{r['skill']} " + ("(his own)" if r["own"] else f"(the team's, {r['by']})") + f" on the run {clk(r['run'][0])} to {clk(r['run'][1])}: "
                       + ("ready and never used" + (f", {r['could_s']:g} s of flag time" if r["could_s"] is not None else "") + ". " if r["unused"] else "")
                       + "".join(f"Ready and not used while {w} from {clk(s_)} ({x:g} s in). " for w, s_, x in r["missed"])
                       + ("Caught after it: " + ", ".join(r["caught"]) + "." if r["caught"] else "Not caught after it."))
    if k == "defence":
        what = f"{r['skill']} " + ("(his own defence)" if r["own"] else f"on {r['foe']}'s {r['on']}")
        return head + (f"{what} used {r['wait_s']:g} s after it was ready" + (" (late)." if r["late"] else ".") if r["cast"] else f"{what} ready for {r['open_s']:g} s and not used.") + f" Push {clk(r['push'][0])} to {clk(r['push'][1])}."
    if k in ("split defended", "push or split, not clear"):
        x = r["r530"]
        return head + f"no push: a split whose defender carries his flag (R-530), {clk(r['push'][0])} to {clk(r['push'][1])}. His run from {clk(x['run_from'])}" \
            + f" ({'his set-off' if x['set_off'] else 'his pickup'}), the flag gone {clk(x['gone'])}. " + "; ".join(
                f"{p['who']} " + ("never on his ground" if p["crossed"] is None else f"crossed {clk(p['crossed'])}" + (", before the run" if p["before"] else "")
                                  + (f", stays {p['stays_s']} s" if p["stays_s"] is not None else ", gone when the flag went") + (" and dies there" if p["died"] else "")) for p in x["pushers"]) + "." \
            + (f" A split play tells it, {clk(x['split_play'][0])} to {clk(x['split_play'][1])}." if x["split_play"] else "") \
            + (f" The end of his carry is not known ({x['end_not_known']}, {clk(x['run'][1])})." if x.get("end_not_known") else "")
    return head + f"pushed {clk(r['push'][0])} to {clk(r['push'][1])} by {', '.join(r['pushers'])}: " + ("; ".join(f"{b['who']} {b['hits']} hits" + (", " + ", ".join(b["skills"]) if b["skills"] else "") for b in r["by"]) or "no team mate did anything to them") \
        + f". Knockdowns on them {r['kd']}, interrupts {r['intr']}, his own hits {r['own_hits']}."


def say_save(r):
    """One row of `flag_saves` in a sentence, for the check of the reading (the report's words are the Sentences lane's)."""
    clk = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    nm = lambda s_: (s_ or "").replace(" PvP", "")
    esc = "collapse" in r                                  # a row of `escapes`: a split player in a collapse, not a runner on a run
    head = f"{clk(r['t'])} {r['team']}'s {r['who']} (" + (f"on the split, {'the whole team turns on it' if r['full'] else 'collapsed on' + (' by ' + ', '.join(r['came']) if r['came'] else '')} {clk(r['collapse'][0])} to {clk(r['collapse'][1])}" if esc else f"run {clk(r['run'][0])} to {clk(r['run'][1])}") + f"), {r['side']}: "
    cost = "" if r.get("cost_s") in (None, 0) else f" Cost: {r['cost_s']:g} s of " + ("his escape." if esc else "flag time.")
    died = " He died within 10 s." if r["died"] else ""
    k = r["kind"]
    if k == "not interrupted":
        return head + (f"{r['of']}'s {nm(r['skill'])} ({r['what']}) not interrupted: " + ("thrown and missed by " if r.get("tried") else "ready, in range and in time: ")
                       + ", ".join(nm(b) for b in r["by"]) + (" (his own among them)" if r["self"] else "") + "." + cost + died)
    if k == "interrupted": return head + f"{r['of']}'s {nm(r['skill'])} interrupted by {', '.join(nm(b) for b in r['by'])}" + (" (the runner himself)." if r["self"] else ".")
    if k == "slowed":
        s = head + f"{nm(r['what'])}" + (f" ({nm(r['skill'])})" if r.get("skill") and r["skill"] != r["what"] else "") + (f" by {', '.join(r['by'])}" if r["by"] else "") + f" for {r['s']:g} s; "
        s += f"taken off by {r['removed']['by']} with {nm(r['removed']['skill'])} after {r['removed']['at']:g} s." if r["removed"] else "no removal took it."
        for o in r["others"]: s += f" {o['by']}'s {nm(o['skill'])} at {o['at']:g} s " + (f"took {', '.join(o['took'])} instead (no fault of his)." if o["took"] else "took nothing the record shows.")
        for c in r["chances"]:
            s += f" {c['by']}{' (the runner)' if c.get('self') else ''} had {', '.join(nm(x) for x in c['skills'])} ready and was free from {c['at']:g} s"
            s += (f"; cast {', '.join(nm(x[0]) + (' on ' + x[1] if x[1] else '') for x in c['then'])} first" if c["then"] else "")
            s += "".join(f"; his {nm(x[0])} begun at {x[1]:g} s was interrupted" + (f" by {nm(x[2])}" if x[2] else "") for x in c.get("stopped") or ())
            s += (f"; his {nm(c['own_removal'][0])} at {c['own_removal'][1]:g} s {c['own_removal'][2]}" if c.get("own_removal") else "") + f"; slowed {c['after_s']:g} s after that."
        if r.get("wait_s") is not None:
            s += f" From the first chance to the removal: {r['wait_s']:g} s, " + (f"{r['slower_pct']}% slower than the usual removal" if r["slower_pct"] > 0 else "no slower than the usual removal" if r["slower_pct"] == 0 else f"{-r['slower_pct']}% quicker than the usual removal") + (": late." if r["late"] else ".")
        return s + cost + died
    if k == "knocked down":
        s = head + f"knocked down by {', '.join(r['by']) or 'an NPC'} ({nm(r['skill'])})" + (", instant and nobody with a knockdown on him: no chance read." if r["instant"] else ".")
        for c in r["chances"]: s += f" {c['by']}{' (the runner)' if c.get('self') else ''} had {', '.join(nm(x) for x in c['skills'])} ready, in reach and free {abs(c['at']):g} s before it."
        if r["out_of_reach"]: s += f" Out of reach with a prevention: {', '.join(r['out_of_reach'])} (no fault for the cast)."
        return s + cost + died
    if k == "prevented": return head + f"{r['of']}'s {nm(r['skill'])} did not knock him down: {', '.join(nm(b) for b in r['by'])} was on him."
    if k == "prot ahead": return head + f"lived through a burst of {r['dmg']} with {', '.join(r['skills'])} on him or landed in time" + (f" ({', '.join(r['by'])})." if r["by"] else ".")
    if k == "removed": return head + f"{nm(r['what'])} taken off after {r['s']:g} s by {', '.join(nm(b) for b in r['by'])}, with nobody free to do it sooner."
    return head + f"{k}: {nm(r.get('skill'))} by {', '.join(nm(b) for b in r['by'])}." + cost


def round2_checks(E):
    """The checks of the data round 2's readings rest on (the specification's section 2; R-707: a field of gvg.report's is checked against the raw record
    before a reading is built on it), counted for one match and summed by every run (`moments.py all` prints them; `say_checks`). What each is for:
    NPCs hold no positions, so balling NPCs is read from hits (3.4); a knight is told by gvg.report's label and its attacks name their target (3.4);
    the effects record names the skill and the caster of a condition on a player (3.1, 3.4, 3.5), which the condition rows do not; a Cripple from Pin
    Down whose caster is no player is an archer's (R-909); a condition on an NPC is in the condition rows alone (3.5). The setup tables, the weapon
    sets and the Mind skills are counted with the readings that rest on them (3.5; steps 7 and 8)."""
    m, F = E.m, E.F
    pl, c = set(m.PL), collections.Counter()
    tracks = {int(k) for k, v in (m.o.get("tracks") or {}).items() if v and v.get("t")}
    for i, ag in enumerate(m.A):
        if i in pl: continue
        c["npc agents"] += 1
        c["npc agents with a track"] += i in tracks
        c["npc agents with a kind"] += bool(ag.get("npc"))
    knight = {i for i, ag in enumerate(m.A) if i not in pl and ag.get("npc") == "knight"}
    for e in m.o["ev"]:
        if e[0] is None: continue
        if e[2] in knight and e[1] in ("at", "dm"):
            c[f"knight {e[1]}"] += 1; c[f"knight {e[1]}, target named"] += e[3] is not None
        elif e[1] == "co" and isinstance(e[2], int) and e[2] not in pl: c["condition rows on an NPC"] += 1
    pin = next((sid for sid, n_ in ((s, tname(F, s)) for s in {e[3] for e in m.o.get("effects") or [] if e[3]}) if n_ == "Pin Down"), None)
    for e in m.o.get("effects") or []:
        if e[2] != "c" or e[0] is None or e[7] is None: continue
        if e[5] not in pl: c["effects record, a condition on an NPC"] += 1; continue
        c[f"condition {e[7]}"] += 1; c[f"condition {e[7]}, skill named"] += bool(e[3]); c[f"condition {e[7]}, caster named"] += e[4] is not None
        if e[7] == "crippled" and e[3] is not None and e[3] == pin:
            c["Pin Down Cripple"] += 1
            c["Pin Down Cripple, " + ("by a player" if e[4] in pl else "by an archer" if e[4] is not None and m.A[e[4]].get("npc") == "archer" else "by an NPC with no kind" if e[4] is not None and not m.A[e[4]].get("npc") else "by another NPC" if e[4] is not None else "no caster")] += 1
    return dict(c)


def say_checks(rows):
    """The checks summed over the matches of a run, as lines; and the faults among them (R-460), which end the run with an error: an NPC that holds a
    track (balling NPCs is read from hits because none does), a knight's attack that names no target, an effects record with a condition on an NPC
    (the readings take those from the condition rows alone)."""
    t = collections.Counter()
    for r in rows: t.update(r or {})
    L, faults = [], []
    if not t: return ["round 2's checks of the data: no match holds them"], []
    L.append(f"round 2's checks of the data (the specification's section 2), {sum(1 for r in rows if r)} matches:")
    L.append(f"  NPC agents: {t['npc agents']:,}; with a position track {t['npc agents with a track']:,}; with gvg.report's kind {t['npc agents with a kind']:,} (one with no kind is never read as a knight)")
    L.append(f"  knights: attack starts {t['knight at']:,}, target named in {t['knight at, target named']:,}; damage rows {t['knight dm']:,}, target named in {t['knight dm, target named']:,}")
    conds = sorted({k[10:] for k in t if k.startswith("condition ") and "," not in k and not k.startswith("condition rows")}, key=lambda k: -t["condition " + k])
    L.append("  conditions on players in the effects record, with the skill named and the caster named: " + "; ".join(f"{k} {t['condition ' + k]:,} ({t[f'condition {k}, skill named']:,}, {t[f'condition {k}, caster named']:,})" for k in conds))
    L.append(f"  Cripples from Pin Down: {t['Pin Down Cripple']:,}; by a player {t['Pin Down Cripple, by a player']:,}, by an archer {t['Pin Down Cripple, by an archer']:,}, by an NPC with no kind {t['Pin Down Cripple, by an NPC with no kind']:,}, "
             f"by another NPC {t['Pin Down Cripple, by another NPC']:,}, no caster {t['Pin Down Cripple, no caster']:,}")
    L.append(f"  conditions on NPCs: {t['condition rows on an NPC']:,} condition rows; {t['effects record, a condition on an NPC']:,} in the effects record (read from the rows alone)")
    if t["npc agents with a track"]: faults.append(f"{t['npc agents with a track']} NPC agents hold a position track")
    if t["knight at"] != t["knight at, target named"] or t["knight dm"] != t["knight dm, target named"]: faults.append("a knight's attack or damage row names no target")
    if t["effects record, a condition on an NPC"]: faults.append(f"the effects record holds {t['effects record, a condition on an NPC']} conditions on NPCs")
    if t["Pin Down Cripple, by another NPC"]: faults.append(f"{t['Pin Down Cripple, by another NPC']} Cripples from Pin Down are by an NPC that is no archer")
    return L, faults


# ---- round 8, job A: the spike's setups and a play's figures (R-911, R-915, R-918, R-994; the specification is docs/opus/execution-round2-draft.md 3.5 with
# docs/opus/groundwork-round2.md B and C). Stored beside the plays and read by nothing (R-496): a kill attempt's `setups`, a play's `figures`.
SETUP_LAND_S = 0.6          # a skill's effect (a new condition, a knockdown, an interrupt, its hex) is its own where it starts inside this long after the landing ...
SETUP_BEFORE_S = 0.2        # ... or this long before it (the record's tenths, written either side of the landing)
SETUP_DOWN_S = 3            # the target was knocked down where the knockdown record has one on him in this long before the landing (the groundwork's B1)
SETUP_ATTACKING_S = 2.0     # the target was attacking where he began an attack in this long before the landing (the slowest swing, a hammer's 1.75 s, with room; Claude's)
SETUP_COND = {"deep_wound": "Deep Wound", "bleeding": "Bleeding", "burning": "Burning", "weakness": "Weakness", "cracked_armor": "Cracked Armor", "blind": "Blind",
              "crippled": "Crippled"}        # a condition as the effects record names it, and as the skill data's `causes` does
SETUP_UNTOLD = "weakness_or_cracked_armor"   # the record's name for the two where it does not tell them apart (359 conditions in 60 matches): no setup is read off or on from it
SETUPS = {                  # skill: (group, the setup its effect hangs on, the effect, the figure of its extra damage in the skill data or None). Group 5: R-921's list
    # for tier 1, as he left it; group 6: figures only (tier 3). Wounding Strike is a figure by R-994; Teinai's Wind's effect is an interrupt (its text; the groundwork's B3)
    "Crushing Blow": (5, ("down",), ("cond", "deep_wound"), None), "Pulverizing Smash": (5, ("down",), ("cond", "deep_wound"), None),
    "Gash": (5, ("cond", "bleeding"), ("cond", "deep_wound"), "+ Damage"), "Chest Thumper": (5, ("cond", "cracked_armor"), ("cond", "deep_wound"), None),
    "Fierce Blow": (5, ("cond", "weakness"), ("cond", "deep_wound"), None), "Teinai's Wind": (5, ("cond", "burning"), ("interrupt",), "+ Cold damage"),
    "Agonizing Chop": (5, ("cond", "deep_wound"), ("interrupt",), None), "Steam": (5, ("cond", "burning"), ("cond", "blind"), "Fire damage"),
    "Axe Rake": (5, ("cond", "deep_wound"), ("cond", "crippled"), "+ Damage"), "Accumulated Pain": (5, ("hexes", 2), ("cond", "deep_wound"), None),
    "Merciless Spear": (5, ("health under", 50), ("cond", "deep_wound"), None), "Cruel Spear": (5, ("still",), ("cond", "deep_wound"), None),
    "Mind Burn": (5, ("energy",), ("cond", "burning"), "+ Fire damage"), "Mind Shock": (5, ("energy",), ("kd",), "+ Lightning damage"),
    "Mind Freeze": (5, ("energy",), ("hex",), "+ Cold damage"),
    "Wearying Strike": (5, ("own enchantment", "Dervish"), ("cond", "deep_wound"), None), "Golden Fang Strike": (5, ("own enchantment", None), ("cond", "deep_wound"), None),
    "Body Blow": (6, ("cond", "cracked_armor"), ("cond", "deep_wound"), None), "Stoning": (6, ("cond", "weakness"), ("kd",), None),
    "Augury of Death": (6, ("health under", 50), None, None), "Wounding Strike": (6, ("own enchantment", "Dervish"), ("cond", "deep_wound"), None),
    "Castigation Signet": (6, ("attacking",), None, None), "Glowing Gaze": (6, ("cond", "burning"), None, None), "Shock Arrow": (6, ("cond", "cracked_armor"), None, None),
    "Glowstone": (6, ("cond", "weakness"), None, None), "Glowing Ice": (6, ("hex of", "Water Magic"), None, None),
    "Aura Slicer": (6, ("own enchantment", None), ("cond", "cracked_armor"), None), "Freezing Gust": (6, ("no hex of", "Water Magic"), ("hex",), None),
    "Angorodon's Gaze": (6, ("own condition",), None, None), "Melandru's Shot": (6, ("moving or down",), ("cond", "crippled"), "+ Damage"),
    "Mystic Twister": (6, ("own enchantment", None), None, "Additional cold damage"), "Bull's Strike": (6, ("moving",), ("kd",), "+ Damage"),
    "\"Coward!\"": (6, ("moving",), ("kd",), None), "Enraged Smash": (6, ("moving",), ("kd",), "+ Damage (on moving foe)")}
MIND = ("Mind Burn", "Mind Shock", "Mind Freeze")       # R-915: their caster is held to a double high set
SETUP_OWN_WEAPON = {"Chest Thumper": ("cracked_armor", "Sundering Weapon")}      # R-1141: a weapon spell on the attacker whose hit gives the condition on the same hit
                            # as the skill's effect ("the cracked armor hits at the same time as the deep wound"): the setup is met with it on him as the attack lands


def setup_words(s):
    """A setup or an effect of SETUPS in words."""
    if s is None: return None
    k, v = s[0], (s[1] if len(s) > 1 else None)
    return {"down": "the target knocked down", "cond": f"{SETUP_COND.get(v)} on the target", "hexes": f"{v} hexes or more on the target", "health under": f"the target under {v}% health",
            "still": "the target not moving", "moving": "the target moving", "moving or down": "the target moving or knocked down", "energy": "more energy than the target",
            "own enchantment": f"{'a ' + str(v) if v else 'an'} enchantment on the caster", "own condition": "a condition on the caster", "attacking": "the target attacking",
            "hex of": f"a {v} hex on the target", "no hex of": f"no {v} hex on the target", "kd": "a knockdown", "interrupt": "an interrupt", "hex": "its hex"}[k]


def effect_words(s):
    if s is None: return None
    return {"cond": SETUP_COND.get(s[1] if len(s) > 1 else None), "kd": "a knockdown", "interrupt": "an interrupt", "hex": "its hex"}[s[0]]


def _conds(E):
    """Every condition by the agent it is on, [(from, to, name)]: on a player from the effects record, on an NPC from the condition rows alone, since the effects
    record holds no condition on an NPC (the specification's section 2). One with no end is read no longer than 30 s."""
    if getattr(E, "_cnd", None) is None:
        m, out, pl = E.m, collections.defaultdict(list), set(E.m.PL)
        for e in m.o.get("effects") or []:
            if e[2] == "c" and e[0] is not None and e[7] and e[5] in pl: out[e[5]].append((e[0] / 10, e[1] / 10 if e[1] is not None else e[0] / 10 + 30, e[7]))
        open_ = {}
        for e in m.o["ev"]:
            if e[0] is None or e[1] not in ("co", "cr") or not isinstance(e[2], int) or e[2] in pl or not e[3]: continue
            k = (e[2], e[3])
            if e[1] == "co": open_.setdefault(k, e[0] / 10)
            elif k in open_: out[e[2]].append((open_.pop(k), e[0] / 10, e[3]))
        for (a, n_), t in open_.items(): out[a].append((t, t + 30, n_))
        E._cnd = out
    return E._cnd


def _team_gives(E, tm):
    """What the bars of a team can give (R-539: a setup no bar of the team gives is the build, not execution): the conditions and knockdown its skills cause
    (the skill data's `causes`), by the skills that cause them; whether any bar holds a hex."""
    if getattr(E, "_gives", None) is None: E._gives = {}
    if tm not in E._gives:
        F, m, g = E.F, E.m, collections.defaultdict(set)
        for a in F.players(tm):
            for sid in m.A[a].get("bar") or []:
                if not sid: continue
                sd = F.sdata(sid)
                for c in sd.get("causes") or []: g[c].add(tname(F, sid))
                if "Hex" in (sd.get("type") or ""): g["hex"].add(tname(F, sid))
                if "Enchantment" in (sd.get("type") or ""): g["enchantment"].add(tname(F, sid))
        E._gives[tm] = g
    return E._gives[tm]


def _mind(E, c, tgt, t):
    """R-915's comparison for a Mind skill that landed at t: gvg.report's energy for its caster and for its target, whoever he is (its model's least and most,
    read from the file for this comparison alone), and what a double high set would have added to the set its caster held (the engine's scale, `Energy._adds`:
    30 off a wand and focus, 32 off a staff, 42 off a shield set, 10 off a single high). None where the model has no figure for one of them."""
    En, m = E.m.energy(), E.m
    if not En.ok: return None
    a, b = En.shown(c, t), En.shown(tgt, t)
    if a is None or b is None: return None
    ts, cs = En._cap.get(c, ((), ()))
    j = bisect.bisect_right(ts, t) - 1
    cap = cs[max(j, 0)] if cs else None
    s = m.snap(c, round(t * 10))
    add, known = En._adds(c, t, s, cap) if cap is not None and s is not None else (None, False)
    mine, his = round((a[0] + a[1]) / 2, 1), round((b[0] + b[1]) / 2, 1)
    return {"caster": mine, "target": his, "adds": None if add is None else round(add, 1), "set_known": bool(known),
            "showed_high": any("Double High" in (x or "") for x in En._sets.get(c) or ()),      # R-915: where he showed none in the match, that is said with the fault
            "want": mine <= his,                                                                  # "for want of energy": the model has the caster at or under the target
            "would": None if add is None else mine + add > his}                                   # the fault: on a double high set he would have had more


def setup_casts(E):
    """Every finished use of a skill of SETUPS by a player, with its setup read as it landed and its own outcome (the specification's 3.5 and section 2: a
    why needs both, the setup off by the record and no effect). The landing is the cast's end where the record closes it; an attack skill the replay opens
    and never closes (a spear or bow attack) lands at its caster's first hit on that target (`aimed`); a use with no landing is not read. A row:
    t (the landing), began, tm, by, on (the target; None where the skill has none), npc (a target that is no player: its conditions are the condition rows',
    a figure only), skill, group, setup, effect (in words), up (the setup was on: True, False, or None where the record does not tell it), untold (Weakness
    and Cracked Armor not told apart), came (the effect followed: True, False, or None where it cannot be read: energy, or an interrupt on a target who was
    not acting), already (the effect was on him before the landing), gives (some bar of the caster's team gives the setup, R-539; None where nothing gives
    it: health, movement, energy), damage (the extra damage the setup gives at the caster's rank, from the skill's own figures), energy (a Mind skill: `_mind`), via (the setup was met by a weapon spell
    on the attacker, R-1141: Chest Thumper with Sundering Weapon on him)."""
    if getattr(E, "_setups", None) is not None: return E._setups
    from forensics import SPELL_FLY_S
    F, m = E.F, E.m
    F.casts()
    for n_ in SETUPS:
        if n_ not in tags(): raise KeyError(f"SETUPS: {n_!r} is not in the tag file")      # R-460
    pl, fx, cn = set(m.PL), _fx(E), _conds(E)
    kds = collections.defaultdict(list)                   # target -> [(second, by, skill id)]
    for k in m.o.get("knockdowns") or []:
        if k[0] is not None: kds[k[2]].append((k[0] / 10, k[1], k[3]))
    irs = collections.defaultdict(list)                   # (by, on) -> the seconds he interrupted him
    for i in m.o.get("interrupts") or []:
        if i[0] is not None: irs[(i[1], i[3])].append(i[0] / 10)
    uses = []                                             # (caster, skill id, began, landed, target or None)
    for tgt, L in aimed(E).items():
        for c, sid, t0, t1, how in L:
            if c in pl and how == "finished" and t1 is not None and tname(F, sid) in SETUPS: uses.append((c, sid, t0, t1, tgt))
    for c in F._casts:                                    # a skill aimed at nobody (Mystic Twister strikes the foes near its caster)
        if c[0] in pl and c[5] == c[0] and c[4] == "finished" and c[3] is not None and tname(F, c[1]) in SETUPS: uses.append((c[0], c[1], c[2], c[3], None))
    cast_at = {(u[0], u[1], round(u[2], 1)) for u in uses}
    for e in F.ev:                                        # an instant ("Coward!", a shout): the record gives its use and no target; the target is told only by its knockdown
        if e[1] == "ca" and e[2] in pl and e[4] is not None and tname(F, e[4]) in SETUPS and (e[2], e[4], round(e[0] / 10, 1)) not in cast_at:
            t = e[0] / 10
            hit = next((b for b, L in kds.items() for u, by, sk in L if by == e[2] and sk == e[4] and abs(u - t) <= SETUP_LAND_S), None)
            uses.append((e[2], e[4], t, t, hit))
    out = []
    for c, sid, t0, t, tgt in uses:
        if tgt is not None and (tgt >= len(m.A) or (tgt in pl and m.team(tgt) == m.team(c)) or (tgt not in pl and m.A[tgt].get("team") in (None, m.team(c)))): continue
        name, sd, tm = tname(F, sid), F.sdata(sid), m.team(c)
        grp, setup, effect, dmg_key = SETUPS[name]
        npc = tgt is not None and tgt not in pl
        win = SPELL_FLY_S if "projectile" in (sd.get("desc") or "") or "Send out" in (sd.get("desc") or "") else SETUP_LAND_S
        lo, hi = t - SETUP_BEFORE_S, t + win
        on = lambda a, nm: any(s_ <= t + .05 and e_ >= t - .1 and n_ == nm for s_, e_, n_ in cn.get(a, ()))
        down = lambda a: any(t - SETUP_DOWN_S <= u <= t + .05 for u, _by, _sk in kds.get(a, ()))
        hexes = lambda a: [q for q in fx.get(a, ()) if q[4] == "h" and q[0] <= t + .05 and q[1] >= t - .1]
        st = None if tgt is None or npc else _states(m, tgt, t)
        k, v = setup[0], (setup[1] if len(setup) > 1 else None)
        up, untold, gives, mind = None, False, None, None
        G = _team_gives(E, tm)
        via = None
        if k == "cond":
            gives = bool(G.get(SETUP_COND[v], set()) - {name})
            if tgt is not None:
                up = on(tgt, v)
                own = SETUP_OWN_WEAPON.get(name)
                if own is not None and own[0] == v and any(q[2] == own[1] and q[4] == "w" and q[0] <= t0 + .05 and q[1] >= t0 - .1 for q in fx.get(c, ())):
                    up, via = True, own[1]                 # on him as the attack began: its end in the record is the hit that spends it
                if not up and v in ("weakness", "cracked_armor") and on(tgt, SETUP_UNTOLD): up, untold = None, True
        elif k == "down":
            gives = bool(G.get("Knockdown"))
            if tgt is not None: up = down(tgt)
        elif k == "hexes":
            gives = bool(G.get("hex"))
            if tgt is not None and not npc: up = len(hexes(tgt)) >= v
        elif k == "health under":
            s_ = None if tgt is None or npc else m.snap(tgt, round(t * 10))
            up = None if s_ is None or s_.get("hp") is None else s_["hp"] < v
        elif k in ("still", "moving", "moving or down"):
            if tgt is not None and st is not None:             # his state at the position sample before the landing (the one after it is the knockdown's own)
                up = (st[0] != "m") if k == "still" else (st[0] == "m" or (k == "moving or down" and down(tgt)))
            if tgt is not None and st is None and k == "moving or down" and down(tgt): up = True
        elif k == "energy":
            mind = None if tgt is None or npc else _mind(E, c, tgt, t)
            up = None if mind is None else not mind["want"]
        elif k == "own enchantment":
            mine = [q for q in fx.get(c, ()) if q[4] == "e" and q[0] <= t + .05 and q[1] >= t - SETUP_BEFORE_S and (v is None or F.sdata(q[6]).get("prof") == v)]
            up = bool(mine)
            gives = any(v is None or (F.sdata(s_).get("prof") == v) for a in ([c] if v else F.players(tm)) for s_ in (m.A[a].get("bar") or [])
                        if s_ and "Enchantment" in (F.sdata(s_).get("type") or ""))
        elif k == "own condition": up = any(s_ <= t + .05 and e_ >= t - .1 for s_, e_, _n in cn.get(c, ()))
        elif k == "attacking":
            if tgt is not None and not npc: up = any(t - SETUP_ATTACKING_S <= u <= t + .05 for u in E.att.get(tgt, ()))
        elif k in ("hex of", "no hex of"):
            if tgt is not None and not npc:
                has = any(F.sdata(q[6]).get("attr") == v for q in hexes(tgt) if not (q[6] == sid and q[3] == c and q[0] >= lo))
                up = has if k == "hex of" else not has
        came, already = None, False
        if effect is not None and tgt is not None:
            if effect[0] == "cond":
                came = any(lo <= s_ <= hi and n_ == effect[1] for s_, e_, n_ in cn.get(tgt, ()))
                already = not came and any(s_ < lo and e_ >= lo and n_ == effect[1] for s_, e_, n_ in cn.get(tgt, ()))
            elif effect[0] == "kd":
                came = any(lo <= u <= hi and (by == c or sk == sid) for u, by, sk in kds.get(tgt, ()))
                already = not came and any(t - KD_S <= u < lo for u, _by, _sk in kds.get(tgt, ()))
            elif effect[0] == "interrupt":
                came = True if any(lo <= u <= hi for u in irs.get((c, tgt), ())) else (False if not npc and F.casting_at(tgt, t - .05) else None)
            elif effect[0] == "hex" and not npc:
                came = any(q[6] == sid and q[3] == c and lo <= q[0] <= hi for q in fx.get(tgt, ()))
        if came and k in ("moving", "moving or down", "still"): up = True      # positions come about once a second: where the effect followed, the setup it hangs on was there
        dmg = None
        if dmg_key is not None:
            rank, _usual = _rank_of(E, c, sd)
            if rank is not None: dmg = round(_rule_val(sd, dmg_key, rank))
        out.append({"t": round(t, 1), "began": round(t0, 1), "tm": tm, "by": c, "on": tgt, "npc": npc, "skill": name, "group": grp, "setup": setup_words(setup),
                    "effect": effect_words(effect), "up": up, "untold": untold, "came": came, "already": already, "gives": gives, "damage": dmg,
                    **({"energy": mind} if k == "energy" else {}), **({"via": via} if via else {})})
    E._setups = sorted(out, key=lambda r: r["t"])
    return E._setups


def setup_missed(r):
    """Tier 1's test on one row of `setup_casts` (R-911, R-918; the specification's 3.5): a skill of group 5 that landed on a player with its setup off by the
    record and no effect of its own; never where the effect was on him already, where Weakness and Cracked Armor are not told apart, or where no bar of the
    team gives the setup (R-539). A Mind skill (R-915): the bonus did not come, he was not burning or down already, and the model has the caster at or under
    the target (`energy.want`). Where the model has him above and the bonus still did not come it is not told: the model or a stance is the cause, not the
    player (Fable Analysis 43's read 1, section 3). It is a why only on a spike that did not kill: the row says what happened, the attempt whether he died."""
    if r["group"] != 5 or r["npc"] or r["on"] is None or r["came"] is not False or r["already"] or r["untold"]: return False
    if r["skill"] in MIND: return bool(r.get("energy") and r["energy"]["want"])
    return r["up"] is False and r["gives"] is not False


def attempt_setups(E, tm, tgt, first, end):
    """Step 1 (the grid's row "Kill attempts: the setups of the spike's skills", tier 1): on one kill attempt, each setup its spike wanted, on the target or
    on the caster himself (R-918), and whether it was up as the spike's skill landed: the rows of `setup_casts` of the attacking team on the target from
    ATT_BEFORE_S before the first big hit to the attempt's end, `at` in s against the first big hit, `where` the setup lies ("target" or "caster"), and
    `missed` (`setup_missed`). Kept on every attempt, killed or not; read by nothing (R-496)."""
    m, out = E.m, []
    for r in setup_casts(E):
        if r["tm"] != tm or r["on"] != tgt or not (first - ATT_BEFORE_S <= r["t"] <= end): continue
        out.append({"skill": r["skill"], "by": m.roles[r["by"]], "at": round(r["t"] - first, 1), "group": r["group"], "setup": r["setup"],
                    "where": "caster" if r["setup"].endswith("on the caster") or r["skill"] in MIND or "via" in r else "target", "up": r["up"], "untold": r["untold"],
                    "effect": r["effect"], "came": r["came"], "already": r["already"], "gives": r["gives"], "damage": r["damage"],
                    **({"energy": r["energy"]} if "energy" in r else {}), **({"via": r["via"]} if "via" in r else {}), "missed": setup_missed(r)})
    return out


def say_setup(r):
    """One setup of a kill attempt in a line (for the prints; the report's words are the Sentences lane's)."""
    up = "not told by the record" if r["up"] is None else "up" if r["up"] else "not up"
    came = "" if r["effect"] is None else f"; {r['effect']} " + ("cannot be read" if r["came"] is None else "came" if r["came"] else "was on him already" if r["already"] else "did not come")
    en = r.get("energy")
    es = "" if not en else f" (energy by the model: caster {en['caster']}, target {en['target']}; a double high set adds {en['adds']}" + ("" if en["showed_high"] else ", none shown in the match") + ")"
    if r.get("via"): up = f"met by {r['via']} on the attacker"
    return f"{r['by']} {r['skill']} at {r['at']:+.1f} s: {r['setup']} {up}{came}{es}" + (" [setup missed]" if r["missed"] else "") + ("" if r["gives"] is not False else " [no bar of the team gives it]")


def setup_table(rows):
    """Each skill's table of setup against outcome over rows of `setup_casts` on players (the check tier 1 rests on, the specification's 3.5): {skill: [setup on
    and the effect came, on and none, off and it came, off and none, the effect on him already, the setup not told, the effect not readable]}."""
    T = collections.defaultdict(lambda: [0] * 7)
    for r in rows:
        if r["npc"] or r["on"] is None: continue
        x = T[r["skill"]]
        if r["up"] is None: x[5] += 1
        elif r["effect"] is None or r["came"] is None: x[6] += 1
        elif r["already"]: x[4] += 1
        else: x[(0 if r["up"] else 2) + (0 if r["came"] else 1)] += 1
    return dict(T)


TREB_KEY = "map:trebuchet"  # gvg.report's agent for the Warrior's Isle trebuchet; its hit is skill 501, Siege Attack (R-1137)
TREB_SKILL = 501
TREB_SHOT_S = (1.0, 2.5)    # a trebuchet's hit lands this long after its lever row (9 of 10 timed hits 1.1 to 2.0 s after one in Work v meow, the print r8-trebuchet): a death
                            # this long after a shot row had the shot as its last hit (a reading from the lever row: the recap gives its hits no time)
TREB_ROW_S = 6              # the lever row of a hit is looked for this long before the recap's second (the one save in the print lands 3.9 s after its row)


def trebuchet_hits(E):
    """R-1137: when a shot of the trebuchet kills or helps kill. Its hits are in no damage row; they are read from gvg.report's recaps of deaths and survived
    spikes (R-636), every recap that holds a hit of the trebuchet's agent. A row: t (the recap's second: the death, or the survived spike), tm, team, id, who,
    kind ("death" or "save"), damage (the trebuchet's, gvg.report's estimate) and hits, share (of all the damage in the recap: no cut-off, R-465), alone (no
    other source in the recap), health (his health as the recap begins), enough (its damage alone is that health or more), after_shot (s from the last lever
    row with no actor, read as the shot, to the recap's second; None where there is none inside TREB_ROW_S), last (a death TREB_SHOT_S after a shot row: the
    shot was the last hit; False where the row is there and the death is not in that time; None where there is no row), helped (the other team from the
    one hit; `own` True where the team hit is the one that last repaired it, by the record's inferred actor), at (where he stood, by his position sample at
    the recap's second) with place (in the hall's words) and trebuchet (which of the hall's two labelled trebuchets he stood nearer, by its side, and how
    far: a fact of where he stood, not of which one fired). Not read, and never a nought (R-460): who fired, and the trebuchet's hits that are in no recap
    (4 of 14 in Work v meow)."""
    if getattr(E, "_treb", None) is not None: return E._treb
    m, F, out = E.m, E.F, []
    tb = {i for i, a in enumerate(m.A) if str(a.get("k") or "").endswith(TREB_KEY)}
    rows = [f for f in (m.o.get("flags") or []) if f[0] is not None and str(f[1]).startswith("catapult")]
    shots = sorted(f[0] / 10 for f in rows if f[1] == "catapult_loaded" and f[2] is None)
    repairs = sorted((f[0] / 10, m.team(f[2])) for f in rows if f[1] == "catapult_repaired" and f[2] in m.PL)
    hall = getattr(E.M, "hall", None)
    labs = [tuple(l["pts"][0]) for l in (hall.labels if hall is not None else ()) if l["kind"] == "point" and l["type"] == "Trebuchet"]
    sides = {v: k for k, v in (E.M.st.side or {}).items()}      # side -> team
    for r in E.recaps:
        hit = [x for x in r.get("dmg") or [] if x[0] in tb or (x[1] == TREB_SKILL and x[0] not in m.PL)]
        if not hit: continue
        a, t = r["who"], r["t"] / 10
        dmg, alld = sum(x[3] or 0 for x in hit), sum(x[3] or 0 for x in r.get("dmg") or [])
        hp = (r.get("hp") or [None])[0]
        row = next((u for u in reversed(shots) if u <= t + .05), None)
        after = None if row is None or t - row > TREB_ROW_S else round(t - row, 1)
        rp = next((tm_ for u, tm_ in reversed(repairs) if u <= t), None)
        s_ = m.snap(a, round(t * 10))
        pos = None if s_ is None else (s_["x"], s_["y"])
        near = min(((round(((pos[0] - q[0]) ** 2 + (pos[1] - q[1]) ** 2) ** .5), q) for q in labs), default=None) if pos is not None else None
        tm = m.team(a)
        out.append({"t": round(t, 1), "tm": tm, "team": m.tag[tm], "id": a, "who": m.roles[a], "kind": r.get("kind"), "damage": round(dmg), "hits": sum(x[4] or 0 for x in hit),
                    "share": round(dmg / alld, 2) if alld else None, "alone": len(r.get("dmg") or []) == len(hit), "health": None if hp is None else round(hp),
                    "enough": None if hp is None else dmg >= hp, "after_shot": after,
                    "last": None if after is None or r.get("kind") != "death" else TREB_SHOT_S[0] <= after <= TREB_SHOT_S[1],
                    "helped": m.tag[3 - tm], "own": None if rp is None else rp == tm, "at": None if pos is None else [round(pos[0]), round(pos[1])],
                    "place": None if pos is None or hall is None else list(hall.place(pos)),
                    "trebuchet": None if near is None else {"side": hall.side(near[1]), "team": m.tag.get(sides.get(hall.side(near[1]))), "far": near[0]}})
    E._treb = sorted(out, key=lambda x: x["t"])
    return E._treb


def say_trebuchet(r):
    """One hit of the trebuchet in a line (for the prints)."""
    c = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"
    what = ("dies" if r["kind"] == "death" else "survives") + f" at {c(r['t'])}"
    part = "the trebuchet alone" if r["alone"] else f"the trebuchet {r['damage']} of the recap's damage ({round(100 * r['share'])}%)" if r["share"] is not None else f"the trebuchet {r['damage']}"
    last = "" if r["last"] is None else "; the last hit, by the lever row" if r["last"] else "; not the last hit, by the lever row"
    shot = "no lever row before it" if r["after_shot"] is None else f"{r['after_shot']} s after a shot row"
    tr = "" if r["trebuchet"] is None else f"; stood {r['trebuchet']['far']} from the trebuchet on {r['trebuchet']['team'] or r['trebuchet']['side']}'s side" + ("" if r["place"] is None else f" ({r['place'][0]}" + (f", side {r['place'][1]}" if r["place"][1] else "") + ")")
    return f"{r['team']} {r['who']} {what}: {part}, {r['damage']} damage on {r['health']} health{last}; {shot}{tr}" + ("; his own team repaired it" if r["own"] else "")


def intr_ready(E, c, side, En):
    """The interrupt chance of stage 1, asked of one cast (a row of `Forensics.casts`) and one team (R-716, R-727, R-742, R-750): the players of `side` with an
    interrupt that can stop that kind of skill, where the cast took at least the time to react and the interrupt's own time to land, the interrupter in reach
    of the caster once he had seen it, the skill off recharge, his hands free, his own aftercast over and he not out of energy by gvg.report's model.
    [(player, skill id)], in the order of the team and of each bar. One reading for the kill attempts (`attempts`) and for a play's figures (`figures`)."""
    F = E.F
    sd_c = F.sdata(c[1])
    took, u = (c[3] - c[2] if c[3] is not None else None), c[2] + REACT_S
    if took is None: return []
    is_intr = lambda sd: intr_kind(sd) is not None
    return [(f, sid) for f in side for sid, sd in _role_skills(F, f, is_intr)
            if can_stop(sd, sd_c) and took + 1e-6 >= REACT_S + intr_time(sd)
            and _far(F.dist(f, c[0], u)) <= intr_range(F, f, sd, u) and _ready(F, f, sid, sd, u) and not F.in_aftercast(f, u)
            and not (En.ok and (En.at(f, u) or {}).get("out") == "yes")]


def intr_casts(E):
    """Every cast by a player of a skill worth interrupting (R-727: either side of the list), with the other team's chance at it (the chance test of stage 1
    asked of every such cast, not of a spike's skills alone; the specification's 3.5): [(began, caster, the players with an interrupt ready (a cast that
    finished), those who threw one at it (gvg.report's attempts, R-639), who stopped it or None)]."""
    if getattr(E, "_intrc", None) is not None: return E._intrc
    F, m = E.F, E.m
    F.casts()
    En, pl = m.energy(), set(m.PL)
    listed = worth("defensive") | worth("offensive")
    side = {1: F.players(1), 2: F.players(2)}
    out = []
    for c in F._casts:
        if c[0] not in pl or c[1] is None or tname(F, c[1]) not in listed or c[4] not in ("finished", "interrupted"): continue
        theirs = side[3 - m.team(c[0])]
        tried = sorted({r[1] for r in E.ia if r[2] == c[0] and r[1] in theirs and c[2] - 0.5 <= r[0] <= (c[3] or c[2] + 1)})
        by = None
        if c[4] == "interrupted":
            w = F._stop.get((c[0], c[2]))
            by = w[0] if w is not None and w[0] in theirs else None
        ready = sorted({f for f, _sid in intr_ready(E, c, theirs, En)}) if c[4] == "finished" else []
        out.append((c[2], c[0], ready, tried, by))
    E._intrc = out
    return out


def immune_casts(E):
    """Every spell a player began at an enemy player, against spell immunity on that player (the specification's 3.5; the groundwork's B4: his "casted into
    SB" is read as an effect whose text bars hostile spells, of any name, since Spell Breaker is on no bar and the immunity played is Aegis; such an effect
    is read no longer than AEGIS_MAX_S, as `thrown` reads it): [(began, caster, target, begun at a target already under it, it finished, the effect
    landed on him while the spell was being cast and the cast stopped)]."""
    if getattr(E, "_immc", None) is not None: return E._immc
    import re
    F, m = E.F, E.m
    F.casts()
    pl, fx = set(m.PL), _fx(E)
    immune = re.compile(r"cannot be the target of (enemy|hostile) spells", re.I)
    up = {a: [(q[0], min(q[1], q[0] + AEGIS_MAX_S)) for q in L if q[4] != "h" and immune.search(F.sdata(q[6]).get("desc") or "")] for a, L in fx.items()}
    out = []
    for c in F._casts:
        if c[0] not in pl or c[5] not in pl or c[1] is None or m.team(c[5]) == m.team(c[0]) or "Spell" not in (F.sdata(c[1]).get("type") or ""): continue
        end = c[3] if c[3] is not None else c[2] + 1
        into = any(s_ <= c[2] <= e_ for s_, e_ in up.get(c[5], ()))
        out.append((c[2], c[0], c[5], into, c[4] == "finished", (not into) and c[4] == "cancelled" and any(c[2] < s_ <= end + .1 for s_, e_ in up.get(c[5], ()))))
    E._immc = out
    return out


def figures(E, A, B, t0, t1):
    """Step 2 (the grid's row "A play's figures: setups, Spell Breaker, interrupts", tier 3): what the players A did over t0 to t1, as figures and no verdict
    (R-911). `setups`: for each skill of SETUPS they landed, on players {n, up (with its setup), untold (the record does not tell it), came (its effect
    followed, where it can be read)} and on NPCs {npc_n, npc_up, npc_untold} (from the condition rows: a figure only), with `wanted` and `met` over the skills on
    players whose setup the record tells. `immune`: their spells begun at an enemy player (spells), those begun at one already under spell immunity (into,
    and into_finished of them), and those that stopped as it landed on him (cancelled: the defence's good play). `interrupts`: the casts by the players B
    of a skill worth interrupting (casts), those A had a chance at (chances: an interrupt ready as it finished, one thrown at it, or it was stopped), those
    A threw at (tried: gvg.report's attempts, R-639, and every one stopped, since the interrupts record holds some its attempts do not) and those A stopped (landed). Read by nothing (R-496)."""
    A, B = set(A), set(B)
    S = {}
    for r in setup_casts(E):
        if r["by"] not in A or not (t0 <= r["t"] <= t1): continue
        x = S.setdefault(r["skill"], {"n": 0, "up": 0, "untold": 0, "came": 0, "npc_n": 0, "npc_up": 0, "npc_untold": 0})
        if r["npc"]: x["npc_n"] += 1; x["npc_up"] += bool(r["up"]); x["npc_untold"] += r["up"] is None
        else: x["n"] += 1; x["up"] += bool(r["up"]); x["untold"] += r["up"] is None; x["came"] += bool(r["came"])
    im = [x for x in immune_casts(E) if x[1] in A and t0 <= x[0] <= t1]
    ic = [x for x in intr_casts(E) if x[1] in B and t0 <= x[0] <= t1]
    return {"setups": S, "wanted": sum(x["n"] - x["untold"] for x in S.values()), "met": sum(x["up"] for x in S.values()),
            "immune": {"spells": len(im), "into": sum(1 for x in im if x[3]), "into_finished": sum(1 for x in im if x[3] and x[4]), "cancelled": sum(1 for x in im if x[5])},
            "interrupts": {"casts": len(ic), "chances": sum(1 for x in ic if x[4] in A or A & set(x[3]) or A & set(x[2])),
                           "tried": sum(1 for x in ic if x[4] in A or A & set(x[3])), "landed": sum(1 for x in ic if x[4] in A)}}


def record(M, rid, plays, E=None, D=None, FL=None, CT=None, ATT=None, PRS=None, TRG=None, BAL=None, POS=None, THR=None, SAV=None, PSH=None, ESC=None, TGT=None, SNR=None):
    """{play id: its execution record} for the plays of one match (kept beside the plays; no play reads it). With the match's deaths (`deaths`), each record
    carries `deaths`: for the play's own players and for the enemy players it met, which deaths fell inside the play (their places in the deaths record), so
    the faults are said on the play (stage X4). With the kill attempts (`attempts`, `pressure`), each carries `attempts` and `pressure` the same way: the
    attempts its own players made on the enemy it met and those made on them, over the whole play, so that question 3 is read attempt by attempt (R-732).
    With the spikes thrown (`thrown`, R-837), `thrown` the same way (R-841: said on the play's row)."""
    E, out = E or Exec(M, rid), {}
    if D is not None: nearest_push(D, plays)              # round 9, R9-2: the flag-push parts of his rule on the deaths with no monk in reach
    for p in plays:
        r = E.play(p)
        if r is None: continue
        if D is not None:
            X, Y, t0, t1 = E.players(p)
            r["deaths"] = {"own": [i for i, d in enumerate(D) if d["id"] in X and t0 <= d["t"] <= t1], "their": [i for i, d in enumerate(D) if d["id"] in Y and t0 <= d["t"] <= t1]}
        if FL is not None or CT is not None:               # the spikes that did not kill and the casts caught inside the play, as places in `fails` and `caught` (stage 1 of the catalogue)
            X, Y, t0, t1 = E.players(p)
            Xs, Ys, tm = set(X), set(Y), p["tm"]
            if FL is not None: r["fails"] = {"own": [i for i, d in enumerate(FL) if d["tm"] == tm and d["id"] in Ys and t0 <= d["t"] <= t1],
                                             "their": [i for i, d in enumerate(FL) if d["tm"] == 3 - tm and d["id"] in Xs and t0 <= d["t"] <= t1]}
            if CT is not None: r["caught"] = {"own": [i for i, c in enumerate(CT) if c["fault"] and c["id"] in Xs and t0 <= c["t"] <= t1],       # the faults alone (R-789): `deaths` has set them
                                              "their": [i for i, c in enumerate(CT) if c["fault"] and c["id"] in Ys and t0 <= c["t"] <= t1]}
        for key, L_ in (("attempts", ATT), ("pressure", PRS), ("thrown", THR)):      # `thrown` (R-841): the spikes thrown inside the play, said on its row
            if L_ is None: continue
            X, Y, t0, t1 = E.players(p)
            Xs, Ys, tm = set(X), set(Y), p["tm"]
            r[key] = {"own": [i for i, a_ in enumerate(L_) if a_["tm"] == tm and a_["id"] in Ys and t0 <= a_["t"] <= t1],
                      "their": [i for i, a_ in enumerate(L_) if a_["tm"] == 3 - tm and a_["id"] in Xs and t0 <= a_["t"] <= t1]}
        if TRG is not None or BAL is not None:             # stage 3: the triggers walked into and the balling inside the play, as places in `triggers` and `balled` (R-745)
            X, Y, t0, t1 = E.players(p)
            Xs, Ys = set(X), set(Y)
            if TRG is not None: r["walked"] = {"own": [i for i, x in enumerate(TRG) if x["id"] in Xs and t0 <= x["t"] <= t1], "their": [i for i, x in enumerate(TRG) if x["id"] in Ys and t0 <= x["t"] <= t1]}
            if BAL is not None: r["balled"] = {"own": [i for i, x in enumerate(BAL) if set(x["ids"]) <= Xs and t0 <= x["t"] <= t1], "their": [i for i, x in enumerate(BAL) if set(x["ids"]) <= Ys and t0 <= x["t"] <= t1]}
        if POS is not None:                                # stage 5: Flail lock, standing in area damage and should have kited inside the play, as places in `positions` (R-745)
            X, Y, t0, t1 = E.players(p)
            Xs, Ys = set(X), set(Y)
            r["positions"] = {"own": [i for i, x in enumerate(POS) if x["id"] in Xs and t0 <= x["t"] <= t1], "their": [i for i, x in enumerate(POS) if x["id"] in Ys and t0 <= x["t"] <= t1]}
        if SAV is not None:                                # round 2 (3.1): the rows of `flag_saves` inside the play, as places in `flag_saves`: `own` where the runner is one of the play's players, `their` where he is an enemy it met
            X, Y, t0, t1 = E.players(p)
            Xs, Ys = set(X), set(Y)
            r["saves"] = {"own": [i for i, x in enumerate(SAV) if x["id"] in Xs and t0 <= x["t"] <= t1], "their": [i for i, x in enumerate(SAV) if x["id"] in Ys and t0 <= x["t"] <= t1]}
        if PSH is not None:                                # round 2 (3.2): the rows of `runner_pushed` inside the play, as places in `runner_pushed`, as `saves`
            X, Y, t0, t1 = E.players(p)
            Xs, Ys = set(X), set(Y)
            r["pushed"] = {"own": [i for i, x in enumerate(PSH) if x["id"] in Xs and t0 <= x["t"] <= t1], "their": [i for i, x in enumerate(PSH) if x["id"] in Ys and t0 <= x["t"] <= t1]}
        if ESC is not None:                                # round 2 (3.4): the rows of `escapes` inside the play, as places in `escapes`, as `saves`
            X, Y, t0, t1 = E.players(p)
            Xs, Ys = set(X), set(Y)
            r["escapes"] = {"own": [i for i, x in enumerate(ESC) if x["id"] in Xs and t0 <= x["t"] <= t1], "their": [i for i, x in enumerate(ESC) if x["id"] in Ys and t0 <= x["t"] <= t1]}
        if SNR is not None:                                # round 2 (step 13a): the rows of `snare_chances` inside the play, as places in `snares`: `own` where the holder of the snare is one of the play's players
            X, Y, t0, t1 = E.players(p)
            Xs, Ys = set(X), set(Y)
            r["snares"] = {"own": [i for i, x in enumerate(SNR) if x["id"] in Xs and t0 <= x["t"] <= t1], "their": [i for i, x in enumerate(SNR) if x["id"] in Ys and t0 <= x["t"] <= t1]}
        if TGT is not None:                                # round 2 (3.4): the play's own row of `split_targets`, as its place in `split_targets` (None where it has none)
            r["targets"] = next((i for i, x in enumerate(TGT) if x["play"] == p["id"]), None)
        X, Y, t0, t1 = E.players(p)                        # round 8, job A, step 2: the play's figures for each side (tier 3, R-911): setups met of wanted, spells into spell immunity, interrupts landed of tried; read by nothing
        r["figures"] = {"own": figures(E, X, Y, t0, t1), "their": figures(E, Y, X, t0, t1)}
        TH = [h for h in trebuchet_hits(E) if t0 <= h["t"] <= t1]      # R-1137: the trebuchet's hits inside the play, deaths and survived spikes, by whose player was hit; only where there is one
        if TH: r["trebuchet"] = {"own": [h for h in TH if h["id"] in set(X)], "their": [h for h in TH if h["id"] in set(Y)], "others": [h for h in TH if h["id"] not in set(X) | set(Y)]}
        NB = {k: npc_balls(E, set(Z), t0, t1) for k, Z in (("own", X), ("their", Y))}      # round 11, item 4 (R-1200): the Dervishes' swings on knights and footmen inside the play, each side's; only where there are any; read by nothing
        if NB["own"] or NB["their"]: r["npc_balls"] = NB
        out[p["id"]] = r
    return out


# ---- R-947's check: do the faults found explain the gap between a team's result and the usual one (round 2; reads stored data, moves no play)
GAP_LISTS = ("deaths", "fails", "triggers", "balled", "positions", "caught", "flag_saves", "runner_pushed", "escapes", "split_targets", "snares")      # the records of a match that hold faults (`flag_cost[rid]`); one a match is run without is said, never passed over in silence
GAP_WORDS = {"deaths": "a death with a missed {k}", "fails": "a spike that did not kill: {k}", "triggers": "walked into: {k}", "balled": "balled up in area damage", "positions": "position: {k}",
             "caught": "a monk's cast caught inside a kill attempt", "flag_saves": "the flag run: {k}", "runner_pushed": "the runner pushed: {k}", "escapes": "the escape from a collapse: {k}",
             "split_targets": "target choice on the split (a death fed)", "snares": "{k}: he got away"}
GAP_DEATH = "deaths"                                # the faults a decision's sentence lists today are those on a death (`cases.usual_sentence`): kept apart in the table


def gap_faults(x, have=None):
    """Every fault the records of one match hold, as (second, team at fault, list, label), in time order. x is `flag_cost[rid]` of a plays file. A death's
    fault is the dying team's (a chance it missed); a failed spike's the attacking team's; a row of the round 2 records is a fault where its `side` says so.
    A row that names no second or no team stops the reading (R-460). `have` collects which of GAP_LISTS the match holds."""
    out = []
    def add(name, r, t, team, k=None):
        if t is None or team is None: raise ValueError(f"a fault row of `{name}` names no second or no team: {str(r)[:200]} (R-460)")
        out.append((float(t), team, name, GAP_WORDS[name].format(k=k)))
    for name in GAP_LISTS:
        if name not in x: continue
        if have is not None: have.add(name)
        for r in x[name]:
            if name in ("deaths", "fails"):
                for f in r.get("faults") or (): add(name, r, r.get("t"), r.get("team"), f if isinstance(f, str) else f["kind"])
            elif name == "split_targets":
                if r.get("fault"): add(name, r, (r.get("t") or [None])[0], r.get("team"))
            elif "side" in r and name != "split_targets":
                if r["side"] == "fault": add(name, r, r.get("t"), r.get("team"), r.get("kind"))
            elif r.get("fault"): add(name, r, r.get("t"), r.get("team"), r.get("skill") if name == "balled" else r.get("kind"))
    return sorted(out)


def gap_check(decisions, fc, matches, top=3):
    """R-947: for each kind of moment, how much of the gap between a team's result and the usual result of the same call goes with faults found, how much with
    none, and which faults carry most; then the largest moments under the usual with no fault of the team's found. `decisions` are the facts a decision's
    sentence is written from (`cases.usual_facts` of the Sentences lane, one row a decision: `rid`, `kind`, `team`, `foe`, `window`, `own.win_points`,
    `usual.win_points`); `fc` the plays file's `flag_cost`. The gap of a decision is its own change in the chance of winning over its window less the usual
    one's, in win points. A decision's faults are those of GAP_LISTS inside its window, the team's own and the other team's apart. No cut-off is set here
    (R-465): the shortfall is the sum of the gaps under the usual, whatever their size; a fault is one whatever it cost. What is not read is counted and
    said: a decision with no usual result (too few like spots), one whose result is not read (the match ends, the exchange runs past the record).
    Returns {"kinds": {kind: row}, "all": row, "largest": [...], "lists": [...], "not_read": {...}}. A row:
      n, mean_gap; shortfall (win points under the usual, summed) and surplus (over it);
      groups: for the team's own faults, {"a fault on a death", "other faults only", "none found"}: decisions, their share, the share of the shortfall,
              mean gap; `their`: the same by the other team's faults, with the share of the surplus;
      fit: the gap fitted on the net count of each kind of fault (the team's less the other team's), least squares: `r2` on the decisions fitted,
           `r2_unseen` on matches held out (`cache.fold_of`, the ten fixed groups), and each fault's `points` (win points a fault) and `carried`
           (points times how often: what it carries of the gaps in all)."""
    import numpy as np
    from cache import fold_of
    F, have = {}, set()
    def faults(rid):
        if rid not in F:
            if rid not in fc: raise ValueError(f"the plays file holds no records of the match {rid} the decisions name (R-460)")
            F[rid] = gap_faults(fc[rid], have)
        return F[rid]
    rows, skipped = [], collections.Counter()
    for d in decisions:
        if not d.get("own") or d["own"].get("win_points") is None: skipped["its result is not read (the match ends first, or the exchange runs past the record)"] += 1; continue
        if not d.get("usual"): skipped["too few like spots with the same call for a usual result"] += 1; continue
        if not d.get("window"): raise ValueError(f"the decision {d.get('id')} has a result and no window (R-460)")
        t0, t1 = d["window"]
        fs = [f for f in faults(d["rid"]) if t0 <= f[0] <= t1]
        own, their = [f for f in fs if f[1] == d["team"]], [f for f in fs if f[1] == d["foe"]]
        if len(own) + len(their) != len(fs): raise ValueError(f"a fault in {d['rid']} is of neither team of the decision {d.get('id')} (R-460)")
        rows.append({"d": d, "gap": d["own"]["win_points"] - d["usual"]["win_points"], "own": own, "their": their})
    labels = sorted({f[3] for r in rows for f in r["own"] + r["their"]})
    def group(fl): return "a fault on a death" if any(f[2] == GAP_DEATH for f in fl) else "other faults only" if fl else "none found"
    def table(R):
        g = np.array([r["gap"] for r in R], float); short, over = float(-g[g < 0].sum()), float(g[g > 0].sum())
        out = {"n": len(R), "matches": len({r["d"]["rid"] for r in R}), "mean_gap": round(float(g.mean()), 2), "shortfall": round(short, 1), "surplus": round(over, 1), "groups": {}, "their": {}}
        for side, tot, sign in (("own", short, -1), ("their", over, 1)):
            for name in ("a fault on a death", "other faults only", "none found"):
                v = np.array([r["gap"] for r in R if group(r[side]) == name], float)
                part = float((sign * v[sign * v > 0]).sum()) if len(v) else 0.0
                out["groups" if side == "own" else "their"][name] = {"decisions": len(v), "share": round(len(v) / len(R), 3), "of_shortfall" if side == "own" else "of_surplus": round(part / tot, 3) if tot else None,
                                                                      "mean_gap": round(float(v.mean()), 2) if len(v) else None}
        X = np.array([[sum(f[3] == L for f in r["own"]) - sum(f[3] == L for f in r["their"]) for L in labels] for r in R], float)
        keep = [j for j in range(len(labels)) if np.any(X[:, j])]
        if keep and len(R) > len(keep) + 1:
            A = np.column_stack([np.ones(len(R)), X[:, keep]])
            r2 = lambda y, yh, mu: None if not ((y - mu) ** 2).sum() else round(1 - float(((y - yh) ** 2).sum() / ((y - mu) ** 2).sum()), 3)
            beta = np.linalg.lstsq(A, g, rcond=None)[0]
            fold = np.array([fold_of(r["d"]["rid"]) for r in R]); yh = np.full(len(R), np.nan)
            for k in sorted(set(fold.tolist())):
                tr = fold != k
                if tr.sum() > len(keep) + 1 and (~tr).sum(): yh[~tr] = A[~tr] @ np.linalg.lstsq(A[tr], g[tr], rcond=None)[0]
            ok = ~np.isnan(yh)
            out["fit"] = {"r2": r2(g, A @ beta, g.mean()), "r2_unseen": r2(g[ok], yh[ok], g[ok].mean()) if ok.sum() > 1 else None,
                          "faults": sorted(({"fault": labels[j], "own": int(sum(sum(f[3] == labels[j] for f in r["own"]) for r in R)), "their": int(sum(sum(f[3] == labels[j] for f in r["their"]) for r in R)),
                                             "decisions": int((X[:, j] != 0).sum()), "points": round(float(b), 2), "carried": round(float(b * np.abs(X[:, j]).sum()), 1)} for j, b in zip(keep, beta[1:])), key=lambda z: z["carried"])}
        return out
    kinds = collections.defaultdict(list)
    for r in rows: kinds[r["d"]["kind"]].append(r)
    largest, taken = [], collections.defaultdict(list)
    for r in sorted((r for r in rows if not r["own"] and r["gap"] < 0), key=lambda r: r["gap"]):      # the largest under the usual with no fault of the team's found: one a moment (a window that overlaps one taken in the same match is the same moment), `top` a kind
        d = r["d"]; w = d["window"]
        if sum(1 for x in largest if x["kind"] == d["kind"]) >= top or any(a <= w[1] and w[0] <= b for a, b in taken[d["rid"]]): continue
        taken[d["rid"]].append(tuple(w))
        largest.append({"rid": d["rid"], "match": " v ".join(matches[d["rid"]]["teams"]), "link": f"https://gvg.report/report/{d['rid']}#map", "t": d["t"], "window": w, "kind": d["kind"], "scenario": d["scenario"],
                        "team": d["team"], "call": d["call"], "chance_at_call": d["chance_at_call"], "own": d["own"]["win_points"], "usual": d["usual"]["win_points"], "gap": round(r["gap"], 1),
                        "kills": d["own"].get("kills"), "deaths": d["own"].get("deaths"), "flag_lead_change": d["own"].get("flag lead change"), "their_faults": [(round(f[0]), f[3]) for f in r["their"]],
                        "match_ends": (fc[d["rid"]].get("end_play") or {}).get("end")})      # where the match ends inside the window the fall is the loss itself: said beside the moment
    return {"kinds": {k: table(v) for k, v in sorted(kinds.items())}, "all": table(rows) if rows else None, "largest": largest, "lists": sorted(have), "missing_lists": [n for n in GAP_LISTS if n not in have],
            "not_read": dict(skipped), "decisions": len(decisions)}


def say_gap(res):
    """R-947's check in words (`gap_check`): the table by kind of moment, the faults that carry most, the largest moments with no fault found."""
    clk = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    pc = lambda v: "  -" if v is None else f"{100 * v:3.0f}%"
    L = [f"R-947: do the faults found explain the gap between a team's result and the usual result of the same call? {res['decisions']} decisions; " + "; ".join(f"{n} left out: {k}" for k, n in res["not_read"].items()) + ".",
         "Faults read from: " + ", ".join(res["lists"]) + ("" if not res["missing_lists"] else ". NOT in this plays file (its faults are not counted): " + ", ".join(res["missing_lists"])) + ".", "",
         "Under the usual. By the team's own faults in the window: share of the decisions / share of the shortfall (win points under the usual, summed) / mean gap.",
         f"{'kind':8} {'n':>6} {'shortfall':>9}  {'a fault on a death':^22}  {'other faults only':^22}  {'none found':^22}  {'fit':>5} {'unseen':>6}"]
    def line(name, r, side, key):
        g = r[side]; cells = "  ".join(f"{pc(g[k]['share'])} {pc(g[k][key])} {('' if g[k]['mean_gap'] is None else format(g[k]['mean_gap'], '+.1f')):>6}".center(22) for k in ("a fault on a death", "other faults only", "none found"))
        f = r.get("fit") or {}
        return f"{name:8} {r['n']:>6} {r['shortfall' if side == 'groups' else 'surplus']:>9.0f}  {cells}  {pc(f.get('r2')):>5} {pc(f.get('r2_unseen')):>6}"
    for k, r in list(res["kinds"].items()) + [("all", res["all"])]: L.append(line(k, r, "groups", "of_shortfall"))
    L += ["", "Over the usual. By the OTHER team's faults in the window: share of the decisions / share of the surplus / mean gap."]
    for k, r in list(res["kinds"].items()) + [("all", res["all"])]: L.append(line(k, r, "their", "of_surplus"))
    L += ["", "`fit`: the share of the spread of the gaps that the counts of faults (the team's less the other team's) account for; `unseen`: the same on matches held out.", "",
          "Which faults carry most (all kinds together; win points a fault, the team's less the other team's; `carried` = points times how often):"]
    for z in (res["all"].get("fit") or {}).get("faults", []): L.append(f"  {z['fault']:58} {z['own'] + z['their']:>6} found in {z['decisions']:>6} decisions  {z['points']:+6.2f} a fault  carried {z['carried']:+9.0f}")
    L += ["", "The largest moments under the usual with no fault of the team's found:"]
    for x in res["largest"]:
        L.append(f"  {x['match']} {clk(x['t'])} ({clk(x['window'][0])} to {clk(x['window'][1])})  {x['link']}  [{x['kind']}: {x['scenario']}] {x['team']}: \"{x['call']}\", {x['chance_at_call']:.0f}% at the call; "
                 f"result {x['own']:+.0f}, usual {x['usual']:+.0f} (gap {x['gap']:+.0f}); killed {x['kills']}, lost {x['deaths']}"
                 + ("" if x.get("flag_lead_change") in (None,) or x["flag_lead_change"] != x["flag_lead_change"] else f", flag lead {x['flag_lead_change']:+.1f}")
                 + ("; the other team's faults in the window: " + ", ".join(f"{clk(t)} {w}" for t, w in x["their_faults"][:4]) if x["their_faults"] else "; no fault of either team found")
                 + ("" if x.get("match_ends") is None or x["match_ends"] > x["window"][1] else f". THE MATCH ENDS INSIDE THE WINDOW, at {clk(x['match_ends'])}: the fall is the loss itself"))
    return "\n".join(L)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit()
    if a[0] == "gap":                                     # python3 execution.py gap <decisions file> <plays file> [--json out] [--top n]: R-947's check on stored data (the decisions: the facts of `cases.usual_facts`, one row a decision)
        import json
        js = a[a.index("--json") + 1] if "--json" in a else None
        with open(a[1], encoding="utf-8") as fh: U_ = json.load(fh)
        with open(a[2], encoding="utf-8") as fh: fc_ = json.load(fh)["flag_cost"]
        res_ = gap_check(U_["decisions"], fc_, U_["matches"], top=int(a[a.index("--top") + 1]) if "--top" in a else 3)
        print(say_gap(res_))
        if js:
            with open(js, "w", encoding="utf-8") as fh: json.dump(res_, fh, ensure_ascii=False, indent=1)
        sys.exit()
    from replaylib import Match
    from state import GameState
    if a[0] == "deaths":                                  # python3 execution.py deaths <report id> [m:ss]: every death with the checked chances missed (stage X4)
        import moments
        from scoreboard import Scoreboard
        st = GameState(Match.from_branch(a[1])); M = moments.Moments(st, Scoreboard(st))
        frm = (lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1]))(a[2]) if len(a) > 2 else 0
        E_ = Exec(M, a[1])
        A_ = attempts(E_); P_ = pressure(E_, A_); T_ = triggers(E_)
        tagged_parts(E_, A_, P_, T_); position_parts(E_, A_, P_, positions(E_))
        for d in deaths(E_, A_, P_, T_):
            if d["t"] >= frm: print(say_death(d, T_) + "\n")
        sys.exit()
    if a[0] == "npcballs":                                # python3 execution.py npcballs <report id>: NPCs balled by a Dervish, stretch by stretch (round 11, item 4)
        import moments
        from scoreboard import Scoreboard
        st = GameState(Match.from_branch(a[1])); M = moments.Moments(st, Scoreboard(st))
        for r in npc_balls(Exec(M, a[1])): print(say_npc_balls(r))
        sys.exit()
    if a[0] in ("saves", "checks", "pushed", "escapes", "targets", "snares"):                    # python3 execution.py saves <report id> [m:ss]: saving a flag run, row by row (round 2, 3.1); checks <report id>: round 2's checks of the data on one match
        import moments
        from scoreboard import Scoreboard
        st = GameState(Match.from_branch(a[1])); M = moments.Moments(st, Scoreboard(st))
        frm = (lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1]))(a[2]) if len(a) > 2 else 0
        E_ = Exec(M, a[1])
        if a[0] == "checks":
            L_, bad_ = say_checks([round2_checks(E_)])
            print("\n".join(L_))
            if bad_: sys.exit("FAULT (R-460): " + "; ".join(bad_))
            sys.exit()
        if a[0] == "targets":                              # python3 execution.py targets <report id> [m:ss]: target choice on the split, play by play (round 2, 3.4)
            for r in split_targets(E_, __import__("jobs").plays(M, M.records()), attempts(E_)):
                if r["t"][0] >= frm: print(say_targets(r) + "\n")
            sys.exit()
        if a[0] == "escapes":                              # python3 execution.py escapes <report id> [m:ss]: escapes from a collapse, row by row (round 2, 3.4)
            for r in escapes(E_, __import__("jobs").plays(M, M.records())):
                if r["t"] >= frm: print(say_escape(r) + "\n")
            sys.exit()
        if a[0] == "snares":                               # python3 execution.py snares <report id> [m:ss]: a snare ready and unused, row by row (round 2, step 13a)
            for r in snare_chances(E_, __import__("jobs").plays(M, M.records())):
                if r["t"] >= frm: print(say_snare(r) + "\n")
            sys.exit()
        if a[0] == "pushed":
            for r in runner_pushed(E_, __import__("jobs").plays(M, M.records())):
                if r["t"] >= frm: print(say_pushed(r) + "\n")
            sys.exit()
        for r in flag_saves(E_, attempts(E_)):
            if r["t"] >= frm: print(say_save(r) + "\n")
        sys.exit()
    if a[0] in ("fails", "caught"):                       # python3 execution.py fails|caught <report id> [m:ss]: the spikes that did not kill with the strip missed; the casts into a ready interrupt (R-743)
        import moments
        from scoreboard import Scoreboard
        st = GameState(Match.from_branch(a[1])); M = moments.Moments(st, Scoreboard(st))
        frm = (lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1]))(a[2]) if len(a) > 2 else 0
        E_ = Exec(M, a[1])
        A_ = attempts(E_); T_ = triggers(E_)
        P_ = pressure(E_, A_)
        tagged_parts(E_, A_, P_, T_); position_parts(E_, A_, P_, positions(E_))
        if a[0] == "caught":                               # the faults at a death are set by `deaths` (R-789); then every player's count, the context for the report
            deaths(E_, A_, P_, T_)
            for r in caught_by_player(E_.caught()): print(f"{r['team']} {r['who']}{' (backline monk)' if r['monk'] else ''}: {r['n']} caught, {r['at_deaths']} at a death; " + ", ".join(f"{k} {v}" for k, v in r["skills"].items()))
            print()
        for d in (fails(E_, A_) if a[0] == "fails" else E_.caught()):
            if d["t"] >= frm: print((say_fail(d, T_) if a[0] == "fails" else say_caught(d)) + "\n")
        sys.exit()
    if a[0] in ("pressure", "even"):                     # python3 execution.py pressure|even <report id> [m:ss]: the pressure attempts (R-741, R-749); the even 8v8s' rows (R-731)
        import moments, jobs
        from scoreboard import Scoreboard
        st = GameState(Match.from_branch(a[1])); M = moments.Moments(st, Scoreboard(st))
        frm = (lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1]))(a[2]) if len(a) > 2 else 0
        E_ = Exec(M, a[1])
        A_ = attempts(E_); P_ = pressure(E_, A_); T_ = triggers(E_)
        tagged_parts(E_, A_, P_, T_); position_parts(E_, A_, P_, positions(E_))
        if a[0] == "pressure":
            for r in P_:
                if r["t"] >= frm: print(say_pressure(r, T_) + "\n")
        else:
            FL_ = fails(E_, A_)
            for row in even_rows(E_, jobs.plays(M, M.records()), A_, P_, deaths(E_, A_, P_, T_), FL_, E_.caught()):
                if row["t1"] >= frm: print(say_even(row, A_, P_, FL_) + "\n")
        sys.exit()
    if a[0] == "attempts":                                # python3 execution.py attempts <report id> [m:ss]
        import moments
        from scoreboard import Scoreboard
        st = GameState(Match.from_branch(a[1])); M = moments.Moments(st, Scoreboard(st))
        frm = (lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1]))(a[2]) if len(a) > 2 else 0
        E_ = Exec(M, a[1])
        A_ = attempts(E_); T_ = triggers(E_)
        P_ = pressure(E_, A_)
        tagged_parts(E_, A_, P_, T_); position_parts(E_, A_, P_, positions(E_))
        for r in A_:
            if r["t"] < frm: continue
            print(say_attempt(r, T_) + "\n")
        sys.exit()
    if a[0] == "positions":                              # python3 execution.py positions <report id> [m:ss]: Flail lock, standing in area damage, should have kited; then each attempt's place (stage 5)
        import moments
        from scoreboard import Scoreboard
        st = GameState(Match.from_branch(a[1])); M = moments.Moments(st, Scoreboard(st))
        frm = (lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1]))(a[2]) if len(a) > 2 else 0
        E_ = Exec(M, a[1])
        A_ = attempts(E_); P_ = pressure(E_, A_); Q_ = positions(E_)
        position_parts(E_, A_, P_, Q_)
        for r in Q_:
            if r["t"] >= frm: print(r["team"], say_position(r))
        print()
        for r in sorted(A_ + P_, key=lambda r: r["t"]):
            w = say_place(r)
            if r["t"] >= frm and w: print(f"{int(r['t'] // 60)}:{int(r['t'] % 60):02d} {r['team']} on the {r['target']} ({'spike' if r.get('kind') != 'pressure' else 'kept in danger'}, {'killed' if r['killed'] else 'he lived'}): {w}")
        sys.exit()
    if a[0] == "thrown":                                  # python3 execution.py thrown <report id> [m:ss] [aegis]: the spikes thrown (R-837); with "aegis", only those into Aegis
        import moments
        from scoreboard import Scoreboard
        st = GameState(Match.from_branch(a[1])); M = moments.Moments(st, Scoreboard(st))
        frm = (lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1]))(a[2]) if len(a) > 2 and ":" in a[2] else 0
        E_ = Exec(M, a[1])
        T_ = thrown(E_, attempts(E_))
        print(f"{len(T_)} spikes thrown; {sum(1 for r in T_ if r['attempt'])} landed as a spike; {sum(1 for r in T_ if r['aegis'])} into Aegis; {sum(1 for r in T_ if r['killed'])} killed")
        for r in T_:
            if r["t"] >= frm and ("aegis" not in a or r["aegis"]): print(say_thrown(r))
        sys.exit()
    if a[0] in ("triggers", "balled"):                   # python3 execution.py triggers|balled <report id> [m:ss]: the triggers walked into; more than one player hit by one cast (stage 3)
        import moments
        from scoreboard import Scoreboard
        st = GameState(Match.from_branch(a[1])); M = moments.Moments(st, Scoreboard(st))
        frm = (lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1]))(a[2]) if len(a) > 2 else 0
        E_ = Exec(M, a[1])
        print("untagged on a bar:", ", ".join(untagged(E_)) or "none")
        for r in (triggers(E_) if a[0] == "triggers" else balling(E_)):
            if r["t"] >= frm: print(r["team"], say_trigger(r) if a[0] == "triggers" else say_balled(r))
        sys.exit()
    from scoreboard import Scoreboard
    import jobs, moments
    st = GameState(Match.from_branch(a[0]))
    M = moments.Moments(st, Scoreboard(st))
    P = jobs.plays(M, M.records())
    for p in P: p.setdefault("id", f"{p['play']}-{p['tm']}-{p['t0']}")
    frm = (lambda s: int(s.split(":")[0]) * 60 + int(s.split(":")[1]))(a[1]) if len(a) > 1 else 0
    E = Exec(M, a[0])
    for p in sorted(P, key=lambda p: p["t0"]):
        if p["t0"] < frm: continue
        r = E.play(p)
        if r is None: continue
        print(f"\n{p['t0'] // 60}:{p['t0'] % 60:02d} {p['play']} ({p['team']}), {r['n'][0]} against {r['n'][1]}, over {r['s']} s: {p['scenario'][:110]}")
        for k in KEYS:
            o, t = r["own"].get(k), (r["their"] or {}).get(k)
            if o or t: print(f"    {k:22} own {'' if o is None else o:>7}   their {'' if t is None else t:>7}   {WORDS[k]}")
