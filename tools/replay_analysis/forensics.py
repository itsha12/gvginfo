"""Forensics: the questions behind an event, each answered with a measurement and that measurement's place among the
same role in every stored match (benchmarks in data/benchmarks/forensics.json, rebuilt with `bench`).

Death questions (why a player died), each over the 20 s before the death unless named:
  position     out of position? distance to the nearest allied healer (and in casting range or not), allies and
               enemies within casting range, nearest enemy, whether the victim was the closest of its team to the enemy
  prots        did it get prots, on time, and the right ones? every prot or heal cast on it (pre-prot, reaction,
               late, interrupted, cancelled), what each prot can act on (from the skill data: blocks act on attacks only,
               damage reduction and heal-on-hit on all damage, knockdown immunity on knockdowns) against the damage mix
               it took, and the allied healers' prots that were ready and in range but not used
  monk_pressure were the healers under interrupt pressure? interrupts, knockdowns, Daze and hexes on the team's healers,
               casts started against casts finished
  sets         was the team taking unnecessary damage off its shield sets? damage taken while holding a set without a
               shield and not casting, and an estimate of what a shield would have stopped (armor 16, knowledge/mechanics.md, Armor:
               armor-respecting damage x (1 - 2^(-16/40)), about 24%); also the HP the shield set adds
  output       was the other team's damage performing? its damage per second on players, how concentrated, the share
               that ignores armor, spikes it landed, against its own matches and the benchmark
  peel         did the victim get peel? what its own team did to the players hitting it (damage, knockdowns,
               interrupts, snares, Blind, Weakness, hexes) and how long each attacker was left free
  casting      did it cast into ready interrupts, and cancel? every cast it started: outcome (finished, interrupted,
               cancelled), whether an enemy with an interrupt that was off recharge was in range (bow range from the
               bow type; spells 1248), whether it was Dazed
  conditions   who applied each condition on it, from how far, whether the attacker was being pressured, the victim's
               set and position then, and whether and how fast the condition was removed (and removal on its own bar)
Each answer carries a verdict (yes / no / partly / unclear) from where the measurement falls among the benchmark: the
cut-offs (BENCH_CUT) are the data's 20th and 80th percentiles for that role, provisional until Denning's rulings
(data/review_labels.json) calibrate them.

Usage:  python3 forensics.py death <report id> <team> <role> <m:ss>   every question for one death
        python3 forensics.py bench                                    rebuild the benchmarks from every stored replay
In code: Forensics(rid); death(rid, team, role, t) -> {question: answer}; lines(answers) -> markdown lines."""
import bisect, collections, json, math, os, statistics, sys
from common import REPO, CAST_R, line
from replaylib import Match

BENCH = os.path.join(REPO, "data", "benchmarks", "forensics.json")
SKILLS = os.path.join(REPO, "data", "skills.json")
BOW_RANGE = {"longbow": 1498, "flatbow": 1498, "recurve": 1273, "hornbow": 1273, "shortbow": 1004}
DEFAULT_BOW = 1498
SHIELD_ARMOR = 16                      # knowledge/mechanics.md, Armor: base shield armor when the requirement is met
SHIELD_CUT = 1 - 2 ** (-SHIELD_ARMOR / 40)
WINDOW = 20                            # seconds before a death that the questions look at
BENCH_CUT = (20, 80)                   # percentiles: below / above = clearly low / high for that role
POS_WINDOWS = (3, 5, 8)                # seconds before a death that position is judged on; the data picks one (bench)
POS_DEFAULT = 5
SNARES = {"crippled", "dazed", "blind", "weakness"}
CHANCE_S = 1.5              # a monk's chance to prot or heal a player under a burst is looked for from its first big hit to this long after (Claude's draft; stage X3 reads it)
PRESSED = 250               # an ally who took this much in the 2 s before is under pressure: a monk casting on him is busy (R-711), not a missed chance
EARSHOT_R = 1010            # a prot cast on the whole party (Shield Guardian) reaches the allies in earshot of its caster: cast within this of a player, it is a prot on him
SPELL_FLY_S = 1.5           # a hit no attack explains is a spell's where its source finished a damaging cast on this player inside this long before it (a projectile's flight)
HIT_JOIN_S = 0.15           # a hit is a cast's own where it lands inside this long of the cast finishing (4,860 of 4,968 in the tenth it finished, ENGINE_NOTES section 44)
SWING_LOOK_S = 3.0          # a hit is an attack's where its attacker began an attack inside this long before it (the slowest swing 2.03 s, and an arrow's flight)
REACT_S = 0.2               # R-716: the time to see a thing and act on it, before the cast itself; ping left out. The clock starts at the first big hit for a prot or
                            # a heal and at the cast's start for an interrupt (R-748)
AFTERCAST_S = 0.75          # knowledge/mechanics.md, Casting: a finished spell, signet or ritual holds its caster this long (no aftercast on an attack skill, stance, shout or flash)
INSTANT_SAME_S = 1.0        # an instant skill recorded both as begun and as used within this long is one use (`Forensics.casts`)
SPIKE_DMG, SPIKE_S = 400, 3 # a spike as `events._spikes` reads it: a monk with one on himself (from its first hit) is not available to another player (R-747)
# R-780: a burst that takes most of a hurt player's health is a spike too, above a floor ("if a player is at 50hp, a skill cast on him that does 50 damage is
# not really a spike"). The share and the floor are the engine's, from the data (R-741; development set, 2026-11-27, 82 matches): at two thirds of his health
# such a burst kills within 8 s about as often as a spike of 400 does (31 to 33% at every floor from 100 to 250, against 33%; at half his health 19 to 20%);
# the floor is half a spike's 400, so that with the pressure line (R-779) a player under about 300 health is read by one or the other.
HURT_SHARE, HURT_FLOOR = 2 / 3, 200
TRIGGER_AFTER_S = 0.3       # a hex's own damage lands inside this long of the attack or cast that set it off (and so of the hex's end)
PACT_S = 120                # Death Pact Signet: its caster dies the next time the player it resurrected dies within this long (the skill's text)
BASE_HEALTH = 480           # a level 20 character's health before runes and weapons: morale and death penalty are a share of this (10% morale is 48 in every recap)
DEEP_WOUND_SHARE, DEEP_WOUND_MAX, DEEP_WOUND_LONGEST = 0.2, 100, 20    # knowledge/mechanics.md, Conditions: a fifth of his maximum, at most 100; an interval with no end recorded is read no longer than 20 s
# The pressure attempt (R-741: "a player kept in danger for a while"; R-749). The line is Denning's (R-779: 225 health, "slightly less than half health";
# Claude's rule had read 175 from the data: as dangerous as a spike). The second and the 90 in 3 s stand as set on the development set, 2026-11-27.
# `cases.py pressure <plays file>` prints the table: what every line on the grid gives, his among them (ENGINE_NOTES section 44).
DANGER_HP = 225             # at or under this many points of health (R-779) ...
DANGER_KEPT_S = 1           # ... for this long or longer (two samples running) ...
DANGER_FIRE = (90, 3)       # ... with this much landed on him by the enemy, hits and degen, inside this many seconds
DANGER_SHARE = 0.55         # the fifth round, F2 (R-1076, amending R-1065's 60% and R-779's figure): with `common.FIT_BUILD` on, the line is 55% of his own maximum
                            # health at that sample (`max_health`: his weapon set, morale or death penalty, Deep Wound) in place of DANGER_HP, in `danger` and in
                            # `death_start`'s fallback alike (one line for "low")
DANGER_QUIET_S = 6          # nothing landed on him for this long ends it; two stretches on a player nearer than this are one (as `events._spikes` holds two spikes on a player 6 s apart)


def fit_line():
    """True where the pressure line is a share of his own maximum health (the fifth round, F2: `common.FIT_BUILD` on), else DANGER_HP points."""
    import common
    return bool(getattr(common, "FIT_BUILD", False))


def danger_line_words():
    """The pressure line as it is read, in words for the rows."""
    return f"{round(DANGER_SHARE * 100)}% of his maximum health" if fit_line() else f"{DANGER_HP} health"


def cast_s(sd):
    """A skill's cast time in seconds, the one reading of it: the skill data's activation; where the skill data has none, the tag file's `cast_s`
    (`data/model/skill_tags.json`, reviewed by Denning: R-764's 1.5 s casts among them). The wiki sync leaves the cast time out of some skills (R-765:
    Shield Guardian, Ethereal Burden, Lava Font, Obsidian Flame and others), and until 2026-11-28 those read as instant: a Shield Guardian was a chance
    on a burst of 0.6 s (his mark on RACK v hdm, 2:11: "Shield Guardian cast time is 1.5s"; the replays agree: 2,775 of 4,092 casts took 1.4 to 1.6 s,
    1,261 a half cast of 0.7 or 0.8). A skill with neither is instant (a stance, a shout, a flash enchantment)."""
    a = sd.get("activation")
    if a: return _act(a)
    import execution as EX
    tg = EX.tags().get((sd.get("name") or "").replace(" (PvP)", "").replace(" PvP", ""))
    return float(tg["cast_s"]) if tg and tg.get("cast_s") else 0.0


def has_aftercast(sd):
    """Does a finished cast of this skill hold its caster for AFTERCAST_S? Spells, signets, rituals and the like; not attack skills, nor anything with no cast time."""
    return "Attack" not in (sd.get("type") or "") and cast_s(sd) > 0


def _act(s):
    """Activation time in seconds from the skill data's text (¼, ½, ¾, 1, 2, 1½ ...)."""
    if not s: return 0.0
    v = 0.0
    for ch in str(s):
        if ch.isdigit(): v = v * 10 + int(ch)
        elif ch in "¼½¾": v += {"¼": .25, "½": .5, "¾": .75}[ch]
    return v


_SK = None
def skilldata():
    global _SK
    if _SK is None:
        o = json.load(open(SKILLS)); L = o if isinstance(o, list) else o.get("skills", o)
        _SK = {}
        for s in L:
            for n in {s["name"], s["name"].replace(" (PvP)", ""), s["name"].replace(" (PvP)", " PvP")}:
                if n not in _SK or "(PvP)" in s["name"]: _SK[n] = s
    return _SK


def clock(t): return f"{int(t // 60)}:{t % 60:04.1f}"


def role_group(m, a):
    r = m.roles.get(a, "")
    if r in ("8 Monk", "7 Monk", "Prot"): return r
    from phases import healer
    return "healer" if healer(m, a) else line(m, a)


class Forensics:
    """One match, indexed for the questions."""
    def __init__(self, rid, m=None):
        self.rid = rid; self.m = m or Match.from_branch(rid); o = self.m.o
        self.tag = {t["id"]: t["tag"] for t in o["meta"]["teams"]}
        self.SN = {int(k): v for k, v in (o.get("skills") or {}).items()}
        self.ev = sorted(o["ev"], key=lambda e: e[0]); self.T = [e[0] for e in self.ev]
        self.sets = {int(k): v for k, v in (o.get("sets") or {}).items()}
        from phases import healer
        self.healers = {a for a in self.m.PL if healer(self.m, a)}
        self._casts = None
        self._dazed = None
        self._hits, self._attack_avg = None, {}
        self._trk, self._dng, self._hl, self._mo, self._dw, self._tk, self._spk = {}, {}, {}, None, None, None, None
        self._dis, self._bar, self._prr = None, None, None       # skills disabled by the enemy; enchantments and spells barred by a hex; the pressure record (`Exec` hands it over)

    # ---- basics
    def name(self, a): return f"{self.tag.get(self.m.team(a), '?')} {self.m.roles.get(a, a)}" if a in self.m.PL else f"NPC {a}"
    def team_of(self, tag): return [k for k, v in self.tag.items() if v == tag][0]
    def players(self, tm): return [a for a in self.m.PL if self.m.team(a) == tm]
    def enemies(self, a): return [b for b in self.m.PL if self.m.team(b) != self.m.team(a)]
    def snap(self, a, t): return self.m.snap(a, round(t * 10))
    def alive(self, a, t): return Match.alive(self.snap(a, t))
    def dist(self, a, b, t): return self.m.dist(a, b, round(t * 10))
    def sname(self, sid): return self.SN.get(sid, str(sid)) if sid is not None else "attack"
    def sdata(self, sid):
        """The skill data's row for a skill id of the replay: by the replay's own name for it, else by its in-game id or its name with the punctuation the
        replays drop (`common.skill_row`: "Harriers Grasp PvP", "Protectors Strike PvP", "Bulls Strike": until the catalogue's stage 3 these eleven skills,
        2% of the casts on the development set, read as skills with no data)."""
        r = skilldata().get(self.sname(sid))
        if not r and sid is not None:
            from common import skill_row
            r = skill_row(sid, self.sname(sid))
        return r or {}
    def events(self, t0, t1, codes=None):
        i, j = bisect.bisect_left(self.T, t0 * 10), bisect.bisect_right(self.T, t1 * 10)
        return [e for e in self.ev[i:j] if codes is None or e[1] in codes]
    def role_of(self, tag, role):
        hit = [a for a in self.m.PL if self.tag.get(self.m.team(a)) == tag and self.m.roles.get(a) == role]
        return hit[0] if hit else None

    def weapon_set(self, a, t):
        s = self.snap(a, t); L = self.sets.get(a) or []
        if not s or s.get("w", -1) is None or s.get("w", -1) < 0 or s["w"] >= len(L): return None
        return L[s["w"]]

    def shield(self, a, t):
        w = self.weapon_set(a, t)
        return None if w is None else "Shield" in w["label"]

    def bow_range(self, a, t):
        w = self.weapon_set(a, t)
        lab = (w or {}).get("label", "").lower()
        for k, v in BOW_RANGE.items():
            if k in lab: return v
        return DEFAULT_BOW

    # ---- health in points, and a player kept in danger (the catalogue's stage 4; R-734, R-741, R-749)
    def _track(self, a):
        """His samples, about one a second: (seconds, health %, state, weapon set), read once."""
        if a not in self._trk:
            T = self.m.TR.get(str(a)) or {}
            self._trk[a] = ([t / 10 for t in T.get("t", ())], T.get("hp", ()), T.get("st", ()), T.get("w") or [-1] * len(T.get("t", ())))
        return self._trk[a]

    def sample(self, a, t, after=False):
        """The place in his samples of the last one at or before t (after: the first at or after t), or None where he has none there."""
        ts = self._track(a)[0]
        i = bisect.bisect_left(ts, t - 1e-6) if after else bisect.bisect_right(ts, t + 1e-6) - 1
        return i if 0 <= i < len(ts) else None

    def max_health(self, a, t):
        """His maximum health at t, in points: the weapon set in his hands (gvg.report's figure for each set, else his base figure), 4.8 a point of morale or
        death penalty as it stood before t (a tenth of the 480 every level 20 character has: a death's own 15% is recorded at the death and is not yet his),
        less Deep Wound while it is on him (a fifth, at most 100). None where the replay holds no health figure for him. Checked against the maximum in
        gvg.report's recaps of deaths and survived spikes (R-707; 2,171 recaps on the development set: within a point at 84%, within a weapon set at 91%)."""
        i = self.sample(a, t)
        ts, _, _, W = self._track(a)
        S = self.sets.get(a) or []
        w = W[i] if i is not None else -1
        base = (S[w].get("hp") if w is not None and 0 <= w < len(S) else None) or self.m.A[a].get("hp")
        if not base: return None
        if self._mo is None:
            self._mo = collections.defaultdict(list)
            for e in self.ev:
                if e[1] == "mo" and e[0] is not None and isinstance(e[5], (int, float)): self._mo[e[2]].append((e[0] / 10, e[5]))
        mor = 0
        for u, n in self._mo.get(a, ()):
            if u < t - .5: mor = n
            else: break
        v = base + BASE_HEALTH * mor / 100
        if self.deep_wound_at(a, t): v -= min(DEEP_WOUND_MAX, DEEP_WOUND_SHARE * v)
        return v

    def deep_wound_at(self, a, t):
        if self._dw is None:
            self._dw = collections.defaultdict(list)
            for e in self.m.o.get("effects", []):
                if e[2] == "c" and e[7] == "deep_wound" and e[0] is not None:
                    self._dw[e[5]].append((e[0] / 10, min(e[1] / 10 if e[1] is not None else 1e9, e[0] / 10 + DEEP_WOUND_LONGEST)))
        return any(s_ <= t <= e_ for s_, e_ in self._dw.get(a, ()))

    def health(self, a, t, after=False):
        """His health in points at his last sample at or before t (after: his first at or after t): the sample's share of `max_health` then. None where unread."""
        i = self.sample(a, t, after)
        if i is None: return None
        ts, hp, st, _ = self._track(a)
        mx = self.max_health(a, ts[i])
        if mx is None or hp[i] is None: return None
        return 0.0 if st[i] == "d" else hp[i] / 100 * mx

    def _taken_index(self):
        """Every hit on a player by the other team's players and NPCs, and the degen on him that is the enemy's or nobody's (gvg.report's, laid on its
        seconds by degen.py; a hall's own degen and a team mate's are not pressure by the enemy): target -> [(second, amount, kind)], kind hit, npc or degen."""
        if self._tk is None:
            m, pl = self.m, set(self.m.PL)
            self._tk = collections.defaultdict(list)
            for e in self.ev:
                if e[1] != "dm" or e[0] is None or e[3] not in pl or not isinstance(e[2], int) or e[2] >= len(m.A) or not isinstance(e[5], (int, float)) or e[5] <= 0: continue
                if m.team(e[2]) in (None, m.team(e[3])): continue
                self._tk[e[3]].append((e[0] / 10, e[5], "hit" if e[2] in pl else "npc", e[2]))
            for tg, v in m.degen().rows.items():
                if tg not in pl: continue
                for u, n, src, kind in v:
                    if src == "map" or (isinstance(src, int) and m.team(src) == m.team(tg)): continue
                    self._tk[tg].append((float(u), n, "degen", src))
            for a in self._tk: self._tk[a].sort(key=lambda x: x[0])
            self._tkt = {a: [x[0] for x in v] for a, v in self._tk.items()}
        return self._tk

    def taken(self, a, t0, t1):
        """What the enemy landed on a in (t0, t1]: {"hit": by their players, "npc": by their NPCs, "degen": degen that is theirs or nobody's} and the rows."""
        L = self._taken_index().get(a) or []
        if not L: return {"hit": 0.0, "npc": 0.0, "degen": 0.0}, []
        T = self._tkt[a]
        rows = L[bisect.bisect_right(T, t0):bisect.bisect_right(T, t1)]
        out = {"hit": 0.0, "npc": 0.0, "degen": 0.0}
        for _, n, k, _s in rows: out[k] += n
        return out, rows

    def danger(self, a, hp=None, kept=None, fire=None):
        """The stretches in which a was kept in danger by the enemy (the pressure attempt, R-741, R-749): his health at or under `hp` points at successive
        samples for `kept` seconds or longer, with `fire[0]` or more landed on him by the enemy (hits by players and NPCs, and degen: `taken`) in the
        `fire[1]` seconds up to one of those samples. A stretch starts at the first sample that finds him at or under the line and is told at the sample
        where both hold; it ends at his death, at the first sample that finds him above the line again, or DANGER_QUIET_S after the last thing landed on
        him where nothing follows (left alone, he is in no attempt). Stretches on him less than DANGER_QUIET_S apart are one (as two spikes on one player are).
        The cut-offs (DANGER_HP, DANGER_KEPT_S, DANGER_FIRE) are set from the data (R-741; `cases.py pressure` prints the table they are read from); with
        `common.FIT_BUILD` on, the line is DANGER_SHARE of his own maximum health at each sample (R-1076).
        [{"t0", "told", "t1", "died", "how": died | escaped | left alone | the match ended}], in time order."""
        share = DANGER_SHARE if hp is None and fit_line() else None        # R-1076: a share of his own maximum at each sample (an explicit hp stays in points)
        hp = DANGER_HP if hp is None else hp; kept = DANGER_KEPT_S if kept is None else kept; fire = DANGER_FIRE if fire is None else fire
        ts, HP, st, _ = self._track(a)
        if not ts: return []
        self._taken_index()
        deaths = [e[0] / 10 for e in self.ev if e[1] == "dt" and e[2] == a and e[0] is not None]
        if a not in self._hl: self._hl[a] = [self.health(a, u) for u in ts]
        H = self._hl[a]
        if share is None: low = [h is not None and st[i] != "d" and 0 < h <= hp for i, h in enumerate(H)]
        else:     # h is the sample's share of max_health then (`health`), so at or under the share of his maximum is the sample's own figure at or under it
            low = [h is not None and st[i] != "d" and 0 < h and HP[i] <= share * 100 for i, h in enumerate(H)]
        landed = lambda u0, u1: sum(r[1] for r in self.taken(a, u0, u1)[1])
        out, i, n = [], 0, len(ts)
        while i < n:
            if not low[i] or ts[i] < 0: i += 1; continue
            j, told, end, how = i, None, None, None
            while j < n and low[j]:
                if told is None:
                    if ts[j] - ts[i] >= kept - 1e-6 and landed(ts[j] - fire[1], ts[j]) >= fire[0]:
                        told = ts[j]
                        rows = self.taken(a, ts[i] - fire[1], ts[j])[1]          # he may have stood low and unharmed for long before it: the stretch starts with the
                        k = len(rows) - 1                                        # run of things landed on him that it is told from, no gap of DANGER_QUIET_S in it
                        while k > 0 and rows[k][0] - rows[k - 1][0] < DANGER_QUIET_S: k -= 1
                        s0 = self.sample(a, rows[k][0]) if rows else i
                        start = ts[max(i, s0 if s0 is not None else i)]
                else:
                    rows = self.taken(a, start - fire[1], ts[j])[1]
                    if rows and ts[j] - rows[-1][0] >= DANGER_QUIET_S: end, how = rows[-1][0] + DANGER_QUIET_S, "left alone"; break
                j += 1
            if told is None: i = max(j, i + 1); continue
            if end is None:
                # he died where a death of his is recorded between the last sample that found him alive and low and the next (the death can be recorded a
                # little before or after the samples either side of it), or the next sample finds him dead
                dead_next = j < n and (st[j] == "d" or not H[j])
                d_ = next((d for d in deaths if ts[j - 1] - .5 < d <= (ts[j] if j < n else ts[j - 1] + 2) + (1.5 if dead_next or j >= n else 1e-6)), None)
                if d_ is not None: end, how = d_, "died"
                elif j < n: end, how = ts[j], "escaped"
                else: end, how = ts[-1], "the match ended"
            if out and start - out[-1]["t1"] < DANGER_QUIET_S and not out[-1]["died"]: out[-1].update(t1=end, how=how, died=how == "died")
            else: out.append({"t0": start, "told": told, "t1": end, "how": how, "died": how == "died"})
            i = max(j, i + 1)
        return out

    def death_start(self, a, td):
        """Where the reading of a death with no spike begins (R-749: the pressure attempt, in place of the heaviest 2 s on him): the start of the stretch
        that kept him in danger until he died (`danger`); where he was not kept there (he fell from above the line and died inside DANGER_KEPT_S, or with
        too little landing on him), the first thing the enemy landed on him after the last sample that found him above the line (DANGER_HP, or with `common.FIT_BUILD`
        on DANGER_SHARE of his own maximum, R-1076); and where nothing of the
        enemy's is recorded on him in the WINDOW before the death (life stolen, his own sacrifice), 2 s before it. Returns (second, kept in danger or not)."""
        if a not in self._dng: self._dng[a] = self.danger(a)
        ep = next((e for e in self._dng[a] if e["died"] and abs(e["t1"] - td) <= .3), None)
        if ep is not None: return ep["t0"], True
        ts, HP, st, _ = self._track(a)
        share = DANGER_SHARE * 100 if fit_line() else None     # the fifth round, F2 (R-1076): the same line as `danger`, a share of his own maximum at that sample
        i = self.sample(a, td - .05)
        j, known = i, False
        while j is not None and j >= 0 and td - ts[j] <= WINDOW:
            h = self.health(a, ts[j])
            known = known or h is not None
            if st[j] != "d" and h is not None and (h > DANGER_HP if share is None else HP[j] > share): break
            j -= 1
        if not known: safe = td - SPIKE_S                  # his health is not in the replay (no figure for his weapon sets): the line cannot be found, so the seconds a spike is read on
        else: safe = ts[j] if j is not None and j >= 0 and td - ts[j] <= WINDOW else td - WINDOW
        rows = self.taken(a, safe, td)[1]
        return (rows[0][0], False) if rows else (td - 2, False)

    def hit_skill(self, a, t, sid):
        """The skill behind a hit: the recorded one, else a skill a finished within 1.5 s before the hit (spells and
        signets are often recorded without their id), else None (an auto-attack)."""
        if sid is not None or a not in self.m.PL: return sid
        self.casts()
        best = None
        for c in self._by_agent.get(a, []):
            if c[4] == "finished" and t - 1.5 <= (c[3] or c[2]) <= t + .1: best = c
        return best[1] if best else None

    def hit_name(self, a, t, sid):
        s2 = self.hit_skill(a, t, sid)
        return self.sname(s2) if s2 is not None else "auto-attack"

    def is_attack(self, sid, kind=None):
        """An attack (can be blocked). Unnamed hits are auto-attacks unless they ignore armor (hex and spell effects)."""
        if sid is None: return kind != "armor_ignoring"
        return "Attack" in (self.sdata(sid).get("type") or "")

    def casts(self):
        """Every cast started: (agent, skill, start s, end s, outcome, target). Outcome: finished; interrupted (an
        interrupt recorded on that cast); "hit while Dazed" (stopped with no recorded interrupt, Dazed, and hit by an
        attack during the cast: Daze makes any attack interrupt a spell); cancelled (stopped otherwise: a fake cast or a
        deliberate cancel). Self casts get the caster as target."""
        if self._casts is None:
            out, open_ = [], {}
            irs = collections.defaultdict(list)
            self._stop = {}                                    # (agent, start of his cast) -> (who stopped it, with which skill id): `stopped_by`
            for i in (self.m.o.get("interrupts") or []): irs[i[3]].append((i[0] / 10, i[4], i[1], i[2]))
            for e in self.ev:
                c, a = e[1], e[2]
                if c == "cs": open_[a] = [a, e[4], e[0] / 10, None, None, e[3] if e[3] is not None else a]
                elif c in ("cf", "ir", "cx") and a in open_:
                    x = open_.pop(a); x[3] = e[0] / 10
                    hit = [k for k, (t, sk, _by, _with) in enumerate(irs.get(a, [])) if abs(t - x[3]) <= .3 and (sk == x[1] or sk is None)]
                    if hit or c == "ir":
                        if hit: self._stop[(a, x[2])] = irs[a].pop(hit[0])[2:]          # each recorded interrupt explains one cast only
                        x[4] = "interrupted"
                    elif c == "cf": x[4] = "finished"
                    elif self.has(a, "c", "dazed", x[2]) and any(d[2] is None or self.is_attack(d[2]) for d in
                                                               [(f[0], f[2], f[4]) for f in self.events(x[2], x[3] + .2, {"dm"}) if f[3] == a]):
                        x[4] = "hit while Dazed"
                    else: x[4] = "cancelled"
                    out.append(tuple(x))
            self._casts = out
            self._use = collections.defaultdict(list); self._by_agent = collections.defaultdict(list)
            for x in out: self._use[(x[0], x[1])].append(x[2]); self._by_agent[x[0]].append(x)
            # An instant skill (a stance, a shout, a flash enchantment, a skill with no cast) is no cast: gvg.report records its use as
            # `skill.activated` ("ca": [t, "ca", agent, None, skill, None]), with no start and no end. It is a use, for the recharge (`last_use`,
            # `ready`), and holds no cast window. A few are recorded with a start as well (8 of 3,478 on the sample of notes 44): one use.
            inst = False
            for e in self.ev:
                if e[1] != "ca" or e[4] is None: continue
                k, t = (e[2], e[4]), e[0] / 10
                if any(abs(u - t) <= INSTANT_SAME_S for u in self._use.get(k, ())): continue
                self._use[k].append(t); inst = True
            if inst:
                for L in self._use.values(): L.sort()
        return self._casts

    def stopped_by(self, c):
        """What stopped an interrupted cast (a row of `casts`), by gvg.report's interrupt record: (the player who stopped it, the name of the skill that
        did), or None where the record names none. The record names a hex as it does an interrupt: a spell on an ally that fails to Shame is a row whose
        skill is Shame (checked against the raw record, R-707: ENGINE_NOTES section 44), also where the hex landed and went inside one tenth of a second
        and the effects record holds no hex at all (RACK v hdm 6:28: his mark, "Healing burst was blocked by shame")."""
        import pressure as PR
        self.casts()
        w = self._stop.get((c[0], c[2]))
        return None if w is None or w[1] is None else (w[0], PR._base(self.sname(w[1])))

    def last_use(self, a, sid, t):
        self.casts(); L = self._use.get((a, sid), [])
        i = bisect.bisect_right(L, t)
        return L[i - 1] if i else -99

    def casting_at(self, a, t):
        self.casts()                                           # the same reading, asked of that player's own casts only (execution.py asks it for every hit)
        return any(c[2] <= t <= (c[3] or c[2] + 1) for c in self._by_agent.get(a, ()))

    def in_aftercast(self, a, t):
        """Is a inside the aftercast of a cast of his own that finished (AFTERCAST_S; R-716: he cannot act)?"""
        self.casts()
        return any(c[4] == "finished" and c[3] is not None and c[3] < t < c[3] + AFTERCAST_S and has_aftercast(self.sdata(c[1])) for c in self._by_agent.get(a, ()))

    def dazed_at(self, a, t):
        """Was a Dazed at t? (Daze doubles a spell's cast time; read once a match from the effects record.)"""
        if self._dazed is None:
            self._dazed = collections.defaultdict(list)
            for e in self.m.o.get("effects", []):
                if e[2] == "c" and e[7] == "dazed" and e[0] is not None: self._dazed[e[5]].append((e[0] / 10, e[1] / 10 if e[1] is not None else 1e9))
        return any(s_ <= t <= e_ for s_, e_ in self._dazed.get(a, ()))

    def ready(self, a, sid, sd, t, hands=True, dis=True):
        """Skill sid off recharge for a at t, a alive, not knocked down and (hands) not already casting; `dis` False leaves the enemy's disables out, so that
        a skill ready but for a disable can be told apart (`chances`)."""
        if not self.alive(a, t) or (hands and self.casting_at(a, t)): return False
        if any(k[0] <= t <= k[0] + 2 for k in self.kds_on(a, t - 3, t)): return False
        if dis and self.disabled(a, sid, t): return False      # disabled by an enemy's skill: no chance, whatever its recharge says
        return t - self.last_use(a, sid, t - .01) >= _act(sd.get("recharge"))

    # ---- a skill disabled by the enemy; enchantments and spells barred by a hex (the catalogue's sections B and D; the match report's readings)
    def _disables(self):
        """{player: [(from, to, the skill ids disabled or None for all, the disabling skill)]}: his skills disabled by an enemy's skill, each for as long as
        that skill's own text gives at its caster's rank: Power Block (the interrupted skill and every skill of its attribute on his bar), Power Lock and
        Complicate (the interrupted skill; Complicate's reach to the foes in the area is not read), Blackout (all of them; its target as `pressure.py`
        reads it: the replays name none), Signet of Humility (his elite), and Diversion (the skill he used under it, from that use to its recharge and
        the added time)."""
        if self._dis is None:
            import pressure as PR, movepower
            self._thief = collections.defaultdict(list)
            m, pl, out = self.m, set(self.m.PL), collections.defaultdict(list)
            base = lambda sid: PR._base(self.sname(sid))
            dur = lambda src, sd, prefer: float(movepower._duration(sd, PR._rank(m, src, sd) if src in pl else movepower.DEFAULT_RANK, prefer) or 0)
            foe = lambda a, b: a in pl and b in pl and m.team(a) != m.team(b)
            for i in m.o.get("interrupts") or []:
                if i[0] is None or i[4] is None or not (foe(i[1], i[3]) or (i[3] in pl and base(i[2]) == "Disrupting Lunge")): continue      # a pet is no player: its Disrupting Lunge is read all the same
                nm, t, tgt = base(i[2]), i[0] / 10, i[3]
                if nm == "Power Block":
                    at = self.sdata(i[4]).get("attr")
                    out[tgt].append((t, t + dur(i[1], self.sdata(i[2]), "disable"), {b for b in (m.A[tgt].get("bar") or []) if b and (b == i[4] or (at and self.sdata(b).get("attr") == at))}, nm))
                elif nm in ("Power Lock", "Complicate"): out[tgt].append((t, t + dur(i[1], self.sdata(i[2]), "disable" if nm == "Power Lock" else "duration"), {i[4]}, nm))
                elif nm in DISABLE_ON_INTERRUPT:               # R-813: a skill whose own text disables the skill it interrupts, for as long as that text gives
                    sd_i, sd_x = self.sdata(i[2]), self.sdata(i[4])
                    if DISABLE_ON_INTERRUPT[nm] and "Spell" not in (sd_x.get("type") or ""): continue
                    if nm == "Lyssa's Assault" and not any(e[2] == "e" and e[5] == i[1] and e[0] is not None and e[0] <= i[0] and (e[1] is None or e[1] >= i[0]) for e in m.o.get("effects") or ()): continue
                    n_ = sum(1 for b in (m.A[i[1]].get("bar") or []) if b and "Signet" in (self.sdata(b).get("type") or "")) if nm == "Signet of Distraction" and i[1] in pl else 1
                    d_ = dur(i[1], sd_i, "disab") * n_
                    if d_: out[tgt].append((t, t + d_ + (_act(sd_x.get("recharge")) if "additional" in (sd_i.get("desc") or "") else 0), {i[4]}, nm))
            prr = self._prr if self._prr is not None else PR.record(self.rid)
            for t, src, tgt, secs, nm in prr.get("disable") or ():
                if nm == "Blackout" and tgt in pl and secs: out[tgt].append((t, t + secs / 8, None, nm))
            self.casts()
            for c in self._casts:
                if c[1] is None or c[4] != "finished" or c[3] is None: continue
                if base(c[1]) == "Signet of Humility" and foe(c[0], c[5]):
                    el = {b for b in (m.A[c[5]].get("bar") or []) if b and self.sdata(b).get("elite")}
                    if el: out[c[5]].append((c[3], c[3] + dur(c[0], self.sdata(c[1]), "duration"), el, "Signet of Humility"))
                if base(c[1]) in ("Arcane Thievery", "Arcane Larceny") and foe(c[0], c[5]):      # R-813: one spell of his, the record does not say which (`thieved`)
                    self._thief[c[5]].append((c[3], c[3] + dur(c[0], self.sdata(c[1]), "duration"), base(c[1])))
            for e in m.o.get("effects") or []:                    # Diversion: a hex that ended as he used a skill (as `pressure.py` reads a cast-prevention hex set off)
                if e[2] != "h" or e[0] is None or e[1] is None or e[5] not in pl or base(e[3]) != "Diversion" or (e[1] - e[0]) / 10 >= 5.5: continue
                s1 = e[1] / 10
                use = next((c for c in self._by_agent.get(e[5], ()) if c[1] is not None and c[3] is not None and s1 - 1.5 <= c[3] <= s1 + .2 and c[4] == "finished"), None)
                if use is not None: out[e[5]].append((use[3], use[3] + _act(self.sdata(use[1]).get("recharge")) + dur(e[4], self.sdata(e[3]), "recharge"), {use[1]}, "Diversion"))
            self._dis = out
        return self._dis

    def thieved(self, a, t):
        """R-813: Arcane Thievery or Arcane Larceny on a at t: one of his spells is disabled and the record does not say which (the thief's bar is not in
        it, and he need never cast what he took). (the skill, from, to) or None: said beside the monk, never read as a skill of his disabled."""
        self._disables()
        return next(((nm, t0, t1) for t0, t1, nm in self._thief.get(a, ()) if t0 <= t <= t1), None)

    def in_reach(self, h, tgt, t0, t1):
        """Was h alive and within cast range of tgt at any tenth from t0 to t1? (A monk out of reach of the target is no part of the reading of his death.)"""
        u = t0
        while u <= t1 + 1e-6:
            if self.alive(h, u) and (self.dist(h, tgt, u) or 1e9) <= CAST_R: return True
            u += .1
        return False

    def disabled(self, a, sid, t):
        """The enemy skill that has a's skill sid disabled at t (`_disables`), or None."""
        return next((nm for t0, t1, ids, nm in self._disables().get(a, ()) if t0 <= t <= t1 and (ids is None or sid in ids)), None)

    def barred(self, a, what, t):
        """A hex on a at t that bars `what`: "enchant" (Shadow Shroud: he cannot be the target of enchantments, so no enchantment prot can be cast on him) or
        "ally spell" (Shame: his next spell that targets an ally fails) or "skill" (Diversion: a monk does not cast through it, R-813). The hex's name, or None. A hex with no end recorded is read to the longest its text
        gives (Shadow Shroud 7 s, Shame 6 s)."""
        if self._bar is None:
            import pressure as PR
            self._bar = collections.defaultdict(list)
            for e in self.m.o.get("effects") or []:
                if e[2] != "h" or e[0] is None: continue
                nm = PR._base(self.sname(e[3]))
                k, cap = {"Shadow Shroud": ("enchant", 7), "Shame": ("ally spell", 6), "Diversion": ("skill", 6)}.get(nm, (None, 0))
                if k: self._bar[(e[5], k)].append((e[0] / 10, e[1] / 10 if e[1] is not None else e[0] / 10 + cap, nm))
        return next((nm for t0, t1, nm in self._bar.get((a, what), ()) if t0 <= t <= t1), None)

    def busy(self, h, tgt, t):
        """R-711: the ally a monk is casting on at t, where it is another ally under pressure (PRESSED in the 2 s before); else None."""
        self.casts()
        for c in self._by_agent.get(h, ()):
            if c[2] <= t <= (c[3] or c[2] + 1) and c[5] is not None and c[5] != tgt and c[5] in self.m.PL and self.m.team(c[5]) == self.m.team(h):
                if sum(d[3] for d in self.damage_on(c[5], t - 2, t)) >= PRESSED: return self.name(c[5])
        return None

    def chances(self, tgt, first, end, kinds, monks=None, died=False, why=False):
        """R-703, R-711, R-713: for each backline monk of tgt's team, each kind in kinds ({kind: test on skill data}) he did not cast on tgt between
        first - 3 s and end: a chance (a moment from REACT_S after first, the time to see the hit and act, R-716 and R-748, to CHANCE_S after it, at which a
        ready skill of that kind, in reach, could still be cast before end, Daze doubling a spell's cast time, with his hands free, his own aftercast over,
        no spike on himself, not himself under pressure and not out of energy), else busy on a player under pressure (R-711), else himself under a spike
        (R-747), else himself under pressure (R-790: PRESSED or more landed on him in the 2 s before, as R-711 reads a player under pressure; his prots and
        his heals alike, R-793), else out of energy; nothing where none.
        R-796: where tgt is himself a backline monk, his own prot or heal on himself is a chance as any other monk's is (`self` on the row), on the same
        time to react, with the skills he can cast on himself (`can_self`: Infuse Health, Heal Other and Aegis are for another player); R-747 and R-790
        speak of a monk's chances for another player and are not read against him here.
        R-802: where tgt died at end (`died`), a monk whose cast of that kind on him began in time and was cut off by the death (cancelled as he died, or
        finished after it: CUT_S) is read for an earlier moment at which that same skill, cast then, would have landed: a chance (`too_late`: the second he
        did begin it, from first), else nothing (the cast is context, `begun`). A cast of his that landed, or one interrupted (R-789's matter), is none.
        The catalogue's section B (built 2026-11-27, R-810): a skill the enemy has disabled is not ready (`disabled`); an enchantment cannot be cast on a target
        under Shadow Shroud, nor a spell by a monk under Shame (`barred`). Where that leaves a monk no chance the row says so (`barred`, `disabled`). A
        chance carries the monk's energy at that moment (`energy`: least and most by gvg.report's model, None where it has none).
        `why`: a monk and kind that would get no row gets one too, with the reason no chance is read (`none`: "not carried", no skill of the kind on
        his bar; "cast", he did cast one on tgt; "dead"; "out of reach" at every moment; "not ready", carried and in reach but at no moment
        castable). Asked for where a row must say why nothing was missed (Deep Wound left on a player who died: `execution.tagged_parts`); such a
        row is no chance and carries none of the reasons above."""
        from common import backline_monk
        En = self.m.energy()
        tm = self.m.team(tgt)
        monks = monks if monks is not None else [h for h in self.players(tm) if backline_monk(self.m, h)]
        self.casts()
        cast = [c for h in monks for c in self._by_agent.get(h, ()) if self.cast_on(c, tgt) and first - 3 <= c[2] <= end]
        moments = [round(first + REACT_S + i / 10, 2) for i in range(int(round((CHANCE_S - REACT_S) * 10)) + 1)]
        out = []
        for h in monks:
            for kind, test in kinds.items():
                his, late = [c for c in cast if c[0] == h and test(self.sdata(c[1]))], None
                if his:                                    # he acted: no chance of this kind, unless he died and the cast came too late to land (R-802)
                    cut = [c for c in his if outcome(c, end) == LATE or (c[4] == "cancelled" and (c[3] is None or c[3] >= end - CUT_S))]
                    if not died or not cut or any(landed(c, end) for c in his):
                        if why: out.append({"kind": kind, "side": "defence", "by": self.name(h), "id": h, "skills": sorted({self.sname(c[1]) for c in his}), "chance": False, "none": "cast"})
                        continue
                    late = min(cut, key=lambda c: c[2])
                sk = [(sid, self.sdata(sid)) for sid in (self.m.A[h].get("bar") or []) if sid and test(self.sdata(sid)) and (h != tgt or can_self(self.sdata(sid)))
                      and (late is None or sid == late[1])]
                if not sk:
                    if why: out.append({"kind": kind, "side": "defence", "by": self.name(h), "id": h, "skills": [], "chance": False, "none": "not carried"})
                    continue
                me = {"self": True} if h == tgt else {}
                if late is not None: me["too_late"] = round(late[2] - first, 1)
                chance = busy = out_e = spk = prs = dsb = bar = en = None
                # R-747: the spikes on the monk himself (SPIKE_DMG inside SPIKE_S from a hit on him), each from its first hit to SPIKE_S after it
                hits = self.damage_on(h, first - SPIKE_S, first + CHANCE_S + SPIKE_S) if h != tgt else ()
                own = [x[0] for x in hits if sum(d[3] for d in hits if x[0] <= d[0] <= x[0] + SPIKE_S) >= SPIKE_DMG]
                near = False
                for u in moments:
                    if late is not None and u >= late[2] - 1e-6: break       # only a moment before the cast he did begin
                    dz = 2 if self.dazed_at(h, u) else 1
                    reach = h == tgt or (self.dist(h, tgt, u) or 1e9) <= CAST_R      # his distance to himself is nought, which is no unknown distance
                    near = near or reach
                    can = [(sid, sd) for sid, sd in sk if reach and u + cast_s(sd) * (dz if "Spell" in (sd.get("type") or "") else 1) <= end + 1e-6]
                    up = [(sid, sd) for sid, sd in can if self.ready(h, sid, sd, u, hands=False, dis=False)]
                    free = not self.casting_at(h, u) and not self.in_aftercast(h, u)
                    # a skill the enemy has disabled is no chance; nor an enchantment on a target under Shadow Shroud (one cast on the whole party, Shield
                    # Guardian, included: R-811), nor a spell on an ally from a monk under Shame, nor any skill from a monk under Diversion (R-813). Each is
                    # said only of a skill he could otherwise have cast at that moment (in reach, in time, off recharge, his hands free): where his hands
                    # were full, that is the reason (`no_time` below), not the hex.
                    shr, shm, dvr = self.barred(tgt, "enchant", u), self.barred(h, "ally spell", u), self.barred(h, "skill", u)
                    ench = lambda sd: "Enchantment" in (sd.get("type") or "")
                    hexd = [(self.sname(sid), shr if shr and ench(sd) else (dvr or shm)) for sid, sd in up if (shr and ench(sd)) or dvr or (shm and "Spell" in (sd.get("type") or ""))]
                    dis = [(self.sname(sid), self.disabled(h, sid, u)) for sid, sd in up if self.disabled(h, sid, u)]
                    if free and dis: dsb = dsb or dis
                    if free and hexd: bar = bar or hexd
                    out_ = {n_ for n_, _ in hexd} | {n_ for n_, _ in dis}
                    ok = [self.sname(sid) for sid, sd in up if self.sname(sid) not in out_]
                    if not ok: continue
                    if self.casting_at(h, u):
                        b_ = self.busy(h, tgt, u)
                        if b_: busy = busy or (b_, ok)
                        continue
                    if self.in_aftercast(h, u): continue
                    if any(s_ <= u <= s_ + SPIKE_S for s_ in own): spk = spk or ok; continue
                    if h != tgt and sum(d[3] for d in self.damage_on(h, u - 2, u)) >= PRESSED: prs = prs or ok; continue      # R-790
                    ex = En.at(h, u) if En.ok else None
                    if ex is not None and ex["out"] == "yes": out_e = out_e or ok; continue
                    chance, en = (u, ok), (None if ex is None else [round(ex["lo"]), round(ex["hi"])]); break
                # R-815: in reach with a skill off recharge and no chance for none of the reasons above: there was no time. Either the hits themselves
                # were too fast (the time to see them and the cast are longer than he lived: `fast`), or his hands were full with a cast begun before he
                # could have seen it, and its aftercast (`hands`: the cast, and whom it was for). Said on the death as no fault.
                nt = None
                if not (chance or late is not None or busy or spk or prs or out_e or bar or dsb) and near:
                    u0 = first + REACT_S
                    cand = [(sid, sd) for sid, sd in sk if self.ready(h, sid, sd, u0, hands=False, dis=False)]
                    if cand:
                        act = min(cast_s(sd) * ((2 if self.dazed_at(h, u0) else 1) if "Spell" in (sd.get("type") or "") else 1) for sid, sd in cand)
                        occ = next((c for c in self._by_agent.get(h, ()) if c[2] <= end and c[1] is not None and (c[3] if c[3] is not None else c[2] + 1) + (AFTERCAST_S if c[4] == "finished" and has_aftercast(self.sdata(c[1])) else 0) > u0), None)
                        if u0 + act > end + 1e-6: nt = {"why": "fast", "need": round(REACT_S + act, 2), "had": round(end - first, 1)}
                        elif occ is not None: nt = {"why": "hands", "casting": self.sname(occ[1]), "on": self.name(occ[5]) if occ[5] in self.m.PL else None, "need": round(REACT_S + act, 2), "had": round(end - first, 1)}
                        if nt: nt["skills"] = [self.sname(sid) for sid, sd in cand]
                if chance: out.append({"kind": kind, "side": "defence", "by": self.name(h), "id": h, "skills": chance[1], "at": round(chance[0] - first, 1), "chance": True,
                                       "energy": en, **me})       # his energy at that moment, least and most by gvg.report's model (None where it has none)
                elif late is not None: continue            # no earlier moment: his cast is context (`begun`), and no "no chance" is said of a monk who acted
                elif busy: out.append({"kind": kind, "side": "defence", "by": self.name(h), "id": h, "skills": busy[1], "busy_on": busy[0], "chance": False, **me})
                elif spk: out.append({"kind": kind, "side": "defence", "by": self.name(h), "id": h, "skills": spk, "spiked": True, "chance": False})
                elif prs: out.append({"kind": kind, "side": "defence", "by": self.name(h), "id": h, "skills": prs, "pressed": True, "chance": False})
                elif out_e: out.append({"kind": kind, "side": "defence", "by": self.name(h), "id": h, "skills": out_e, "out_of_energy": True, "chance": False})
                elif bar: out.append({"kind": kind, "side": "defence", "by": self.name(h), "id": h, "skills": sorted({n_ for n_, _ in bar}), "barred": sorted({b_ for _, b_ in bar}), "chance": False})
                elif dsb: out.append({"kind": kind, "side": "defence", "by": self.name(h), "id": h, "skills": sorted({n_ for n_, _ in dsb}), "disabled": sorted({b_ for _, b_ in dsb}), "chance": False})
                elif nt: out.append({"kind": kind, "side": "defence", "by": self.name(h), "id": h, "skills": nt.pop("skills"), "no_time": nt, "chance": False, **me})
                elif why: out.append({"kind": kind, "side": "defence", "by": self.name(h), "id": h, "skills": [self.sname(sid) for sid, _sd in sk], "chance": False,
                                      "none": "dead" if not self.alive(h, first + REACT_S) else "out of reach" if not near else "not ready"})
        return out

    def taken_in_time(self, a, first, kinds, end=None):
        """R-715: the kinds in kinds ({kind: test on skill data}) that a team mate cast on a in time, from 3 s before first to CHANCE_S after it (the seconds a
        chance is looked for, as on a kill attempt): the team took that chance, so it is no fault and is not listed against a monk who held back.
        R-797: only a cast that landed is taken: it finished (one interrupted or cancelled is none) and, where he died at end, finished before he died."""
        self.casts()
        tm = self.m.team(a)
        return [k for k, test in kinds.items() if any(self.cast_on(c, a) and first - 3 <= c[2] <= first + CHANCE_S and test(self.sdata(c[1])) and landed(c, end)
                                                      for h in self.players(tm) for c in self._by_agent.get(h, ()))]

    def begun(self, a, first, kinds, end=None):
        """R-797: the casts of the kinds in kinds begun on a from 3 s before first to his death at end (to CHANCE_S after first where no end is given) that
        never landed (interrupted, cancelled, or finished after he died): context beside a death, [kind, skill, seconds after first, how it ended, who
        began it]."""
        self.casts()
        tm = self.m.team(a)
        return sorted(([k, self.sname(c[1]), round(c[2] - first, 1), outcome(c, end), self.name(c[0])] for k, test in kinds.items() for h in self.players(tm) for c in self._by_agent.get(h, ())
                       if self.cast_on(c, a) and first - 3 <= c[2] <= (first + CHANCE_S if end is None else end) and test(self.sdata(c[1])) and not landed(c, end)), key=lambda r: (r[2], r[1]))

    def cast_on(self, c, tgt):
        """Is cast c (a row of `casts`) a cast on player tgt? Its target is tgt; or it is a prot on the whole party (PROT_RULES `party`: Shield Guardian,
        cast on nobody) by a team mate within earshot of him as it began."""
        if c[5] == tgt: return True
        r = prot_rule(self.sdata(c[1]))
        return bool(r and r.get("party") and c[0] in self.m.PL and tgt in self.m.PL and self.m.team(c[0]) == self.m.team(tgt) and (c[0] == tgt or (self.dist(c[0], tgt, c[2]) or 1e9) <= EARSHOT_R)
                    and not self.barred(tgt, "enchant", c[3] if c[3] is not None else c[2]))      # R-811: not on a player under Shadow Shroud as it lands

    def hits_on(self, a):
        """Every hit on player a by the other team's players and NPCs, in time order, each told as an attack, a spell or neither (R-791: a block stops
        attacks, Aegis attacks and spells, Spell Breaker spells): [(second, amount, source, class, direct, cast second, armoured, critical)]. gvg.report
        writes the parts of one hit as rows of their own (an attack skill's added damage comes as a row that ignores armour beside the blow itself), so
        the rows of one source on him in one tenth are one hit: `amount` their sum, `armoured` the part that respects armour (its kinds damage and
        critical), `critical` where a row is one. The replays name no skill on a hit, so `class` is read from what its source was doing (checked
        against the raw record, R-707: ENGINE_NOTES section 44): "attack" where he finished an attack skill inside HIT_JOIN_S of it (an attack skill is
        a cast in the record and starts no attack), where a row is critical, where an armoured hit follows an attack he began in the SWING_LOOK_S
        before it, and for an NPC's armoured hit; "spell" ("skill" for a signet or a touch skill) where he finished a cast that damages a foe inside
        HIT_JOIN_S of it, or one on this player in the SPELL_FLY_S before it (a projectile; a hit that comes a moment after its cast), `direct` where
        that cast was on this player and `cast second` when it finished; else "other" (a hex's own damage, damage that stays at a spot)."""
        if self._hits is None:
            import execution as EX
            m, pl = self.m, set(self.m.PL)
            self.casts()
            fin, att = {}, collections.defaultdict(list)
            for src, L in self._by_agent.items():
                rows = []
                for c in L:
                    if c[4] != "finished" or c[3] is None or c[1] is None: continue
                    sd = self.sdata(c[1]); ty = sd.get("type") or ""
                    if "Attack" in ty: rows.append((c[3], "attack", c[5])); continue
                    tg = EX.tags().get((sd.get("name") or "").replace(" (PvP)", ""))
                    if (tg["on"].get("adds damage") == "foe") if tg else ("damage" in (sd.get("desc") or "").lower() and "foe" in (sd.get("target") or "").lower()):
                        rows.append((c[3], "spell" if "Spell" in ty else "skill", c[5]))
                rows.sort(key=lambda r: r[0]); fin[src] = ([r[0] for r in rows], rows)
            for e in self.ev:
                if e[1] == "at" and e[0] is not None: att[e[2]].append(e[0] / 10)
            grp = collections.OrderedDict()                    # (target, source, tenth) -> the rows of one hit
            for e in self.ev:
                if e[1] != "dm" or e[0] is None or e[3] not in pl or not isinstance(e[2], int) or e[2] >= len(m.A) or not isinstance(e[5], (int, float)) or e[5] <= 0: continue
                if m.team(e[2]) in (None, m.team(e[3])): continue
                grp.setdefault((e[3], e[2], e[0]), []).append((e[5], e[6] if len(e) > 6 else None))
            self._hits = collections.defaultdict(list)
            rank = {"attack": 3, "spell": 2, "skill": 1}
            for (tg_, src, t10), rows in grp.items():
                t, n = t10 / 10, sum(r[0] for r in rows)
                resp, crit = sum(r[0] for r in rows if r[1] != "armor_ignoring"), any(r[1] == "critical" for r in rows)
                cls, direct, cast_t = None, False, None
                T, R = fin.get(src) or ((), ())
                near = R[bisect.bisect_left(T, t - HIT_JOIN_S - 1e-6):bisect.bisect_right(T, t + HIT_JOIN_S + 1e-6)]
                if near:
                    r = max(near, key=lambda r: (rank[r[1]], r[2] == tg_))
                    cls, direct, cast_t = r[1], r[2] == tg_, r[0]
                if cls != "attack" and crit: cls, direct, cast_t = "attack", False, None
                if cls is None and resp:
                    A = att.get(src) or ()
                    j_ = bisect.bisect_right(A, t + 1e-6)
                    if src not in pl or (j_ and A[j_ - 1] >= t - SWING_LOOK_S): cls = "attack"
                if cls is None:
                    late = [r for r in R[bisect.bisect_left(T, t - SPELL_FLY_S - 1e-6):bisect.bisect_right(T, t + 1e-6)] if r[1] != "attack" and r[2] == tg_]
                    if late: cls, direct, cast_t = late[-1][1], True, late[-1][0]
                self._hits[tg_].append((t, n, src, cls or "other", direct, cast_t, resp, crit))
            for a_ in self._hits: self._hits[a_].sort(key=lambda x: x[0])
            by = collections.defaultdict(list)
            for L in self._hits.values():
                for x in L:
                    if x[3] == "attack": by[x[2]].append(x[1])
            self._attack_avg = {k: sum(v) / len(v) for k, v in by.items()}
        return self._hits.get(a) or []

    def attack_avg(self, src):
        """What an attack of this source that landed on a player did on average this match (R-791: a block is an average), or None where none landed."""
        self.hits_on(src)
        return self._attack_avg.get(src)

    def trigger_rows(self):
        """The hits that are a hex's own doing: damage a player took from a hex on him that punishes what he did (the tags: a hex that adds damage on a foe
        with the trigger attacking, casting or using a skill: Empathy, Backfire, Spiteful Spirit, Visions of Regret, Insidious Parasite, Price of Failure and
        the like). The damage rows carry no skill, so a row is the hex's where it is from the hex's caster on the hexed player while the hex was on him (to
        TRIGGER_AFTER_S after it) and its amount is one the hex's text gives for some rank (its progression in the skill data). Checked (R-707, development
        set): under Empathy the rows from its caster come in multiples of one amount (47, 94, 141: the Mesmer's rank), and 91% of the attacks that finish
        under it have one. {hexed player: [(second, the hex's caster, amount, the hex's name)]}, in time order."""
        if getattr(self, "_trg", None) is None:
            import json, os
            here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
            T = {v["name"]: v for v in json.load(open(os.path.join(here, "data", "model", "skill_tags.json"), encoding="utf-8"))["skills"].values()}
            m, pl, hexes = self.m, set(self.m.PL), collections.defaultdict(list)
            for e in m.o.get("effects") or []:
                if e[2] != "h" or e[0] is None or not e[3] or e[5] not in pl or e[4] not in pl: continue
                sd = self.sdata(e[3]); name = (sd.get("name") or "").replace(" (PvP)", "")
                t = T.get(name)
                if not t or "adds damage" not in t["parts"] or t["on"].get("adds damage") != "foe" or not set(t["trigger"]) & {"attacking", "casting", "using a skill"}: continue
                vals = {v for p in sd.get("prog") or [] if "amage" in p.get("name", "") or "steal" in p.get("name", "") for v in p.get("values") or []}
                if vals: hexes[(e[4], e[5])].append((e[0] / 10, (e[1] / 10 if e[1] is not None else e[0] / 10 + 30) + TRIGGER_AFTER_S, name, vals))
            out = collections.defaultdict(list)
            for e in self.ev:
                if e[1] != "dm" or e[0] is None or (e[2], e[3]) not in hexes or not isinstance(e[5], (int, float)): continue
                u = e[0] / 10
                h = next((h for h in hexes[(e[2], e[3])] if h[0] <= u <= h[1] and any(abs(e[5] - v) <= .6 for v in h[3])), None)
                if h is not None: out[e[3]].append((u, e[2], e[5], h[2]))
            self._trg = out
        return self._trg

    def spikes(self, tm):
        """Every spike by team tm, as `events._spikes` gives them, each with a sixth part: None for a spike of SPIKE_DMG inside SPIKE_S, and for a burst on a
        hurt player (R-780) his health in points as it began. A burst on a hurt player: HURT_FLOOR or more inside SPIKE_S by their players' hits (those a
        hex did to him for attacking or casting through it left out, `trigger_rows`: a warrior attacking through Empathy is not being spiked) that is
        HURT_SHARE or more of the health the replay last found him at before its first hit; none is read inside a spike's own reading (from its first hit
        to 8 s after it) or in the 6 s before one (it is that spike coming), and two on a player are 6 s apart, as two spikes are. The spikes of 400 are
        untouched by it: every reading built on them reads as before."""
        if self._spk is None: self._spk = {}
        if tm not in self._spk:
            import events as EV
            full = EV._spikes(self, tm)
            hits, deaths = collections.defaultdict(list), collections.defaultdict(list)
            for e in self.ev:
                if e[1] == "dm" and e[2] in self.m.PL and e[3] in self.m.PL and self.m.team(e[2]) == tm and self.m.team(e[3]) != tm and (e[5] or 0) > 0:
                    hits[e[3]].append((e[0] / 10, e[2], e[4], e[5]))
                elif e[1] == "dt": deaths[e[2]].append(e[0] / 10)
            out = [x + (None,) for x in full]
            trg = self.trigger_rows()
            for tgt, H in hits.items():
                own = {(round(u * 10), s_) for u, s_, _n, _h in trg.get(tgt, ())}
                H = [h for h in H if (round(h[0] * 10), h[1]) not in own]        # what a hex did to him for attacking or casting through it is his own doing, no burst of theirs
                sp, last = [x[0] for x in full if x[1] == tgt], -99
                for i, h in enumerate(H):
                    if h[0] - last < 6 or any(s_ - 6 < h[0] <= s_ + 8 for s_ in sp): continue
                    win = [x for x in H[i:] if x[0] <= h[0] + SPIKE_S]
                    n = sum(x[3] for x in win)
                    if n < HURT_FLOOR or n >= SPIKE_DMG: continue
                    hp = self.health(tgt, h[0] - .05)
                    if not hp or n < HURT_SHARE * hp: continue
                    last = h[0]
                    out.append((h[0], tgt, n, win, any(h[0] <= d <= h[0] + 8 for d in deaths[tgt]), hp))
            self._spk[tm] = sorted(out, key=lambda x: (x[0], x[1]))
        return self._spk[tm]

    def pact_kill(self, a, td):
        """R-783: did a die at td by his own Death Pact Signet? The signet's text: "Resurrect target party member ... The next time that ally dies within 120
        seconds, so do you." So the pact kills its caster: read as a finished cast of it by a inside PACT_S before td, on an ally whose next death after
        that cast is recorded in the same fifth of a second as a's own. Checked on the development set (R-707): of 104 finished casts where both players
        died afterwards, 61 are at the very tenth and one within 3 s. Returns (the ally whose death killed him, the second the cast finished) or None.
        (Built the wrong way round at first, the resurrected player read as the one the pact kills: found on 옷옷옷옷 v cope 4:34, where cope's Mesmer, the
        signet's caster, dies with nothing landed as the 7 Monk he had resurrected dies.)"""
        self.casts()
        if getattr(self, "_dts", None) is None:
            self._dts = collections.defaultdict(list)
            for e in self.ev:
                if e[1] == "dt" and e[0] is not None: self._dts[e[2]].append(e[0] / 10)
        for c in self._by_agent.get(a, ()):
            g = c[5]
            if g is None or g == a or c[4] != "finished" or c[3] is None or not td - PACT_S <= c[3] < td or "Death Pact" not in self.sname(c[1]): continue
            nxt = next((d for d in sorted(self._dts.get(g, ())) if d > c[3]), None)          # "the next time that ally dies"
            if nxt is not None and abs(nxt - td) <= .2: return g, c[3]
        return None

    def killed_from(self, a, t):
        """Where the reading of the death of a at t begins, and what killed him: the first big hit of the spike that killed him (`events._spikes`, as his kill
        attempt reads it, "spike": a burst on a hurt player among them, R-780); else the start of the pressure that kept him in danger until he died ("pressure", R-749: in place of the heaviest 2 s
        on him, which read every death with no spike until the catalogue's stage 4); else, where he was not kept in danger, the first thing landed on him
        after he was last above the line ("neither"; `death_start`). The death account and the faults said on a death read a monk's chance from here."""
        S = [x for x in self.spikes(3 - self.m.team(a)) if x[1] == a and x[0] <= t <= x[0] + 8]
        if S:
            win = S[-1][3]
            return ([x for x in win if x[3] >= 60] or win)[0][0], "spike"
        bt, kept = self.death_start(a, t)
        return bt, "pressure" if kept else "neither"

    def damage_on(self, a, t0, t1):
        return [(e[0] / 10, e[2], e[4], e[5] or 0, e[6] if len(e) > 6 else None) for e in self.events(t0, t1, {"dm"})
                if e[3] == a and e[2] in self.m.PL and self.m.team(e[2]) != self.m.team(a) and (e[5] or 0) > 0]

    def effects_on(self, a, fam, t0, t1):
        """Effects (family c condition, h hex, e enchantment) on a that started in the window:
        (start s, end s or None, caster, name or skill, how it ended)."""
        return [(e[0] / 10, e[1] / 10 if e[1] is not None else None, e[4], e[7] if fam == "c" else self.sname(e[3]), e[6])
                for e in self.m.o.get("effects", []) if e[2] == fam and e[5] == a and e[0] is not None and t0 * 10 <= e[0] <= t1 * 10]

    def conds_on(self, a, t0, t1):
        return [(x[0], x[2], x[3]) for x in self.effects_on(a, "c", t0, t1) if x[3]]

    def has(self, a, fam, name, t):
        """Was effect name (condition name, or skill name) on a at time t?"""
        for e in self.m.o.get("effects", []):
            if e[2] != fam or e[5] != a or e[0] is None or e[0] > t * 10: continue
            if (e[7] if fam == "c" else self.sname(e[3])) == name and (e[1] is None or e[1] >= t * 10): return True
        return False

    def kds_on(self, a, t0, t1):
        return [(k[0] / 10, k[1], self.sname(k[3])) for k in (self.m.o.get("knockdowns") or []) if k[2] == a and t0 * 10 <= k[0] <= t1 * 10]

    def intr_on(self, a, t0, t1):
        """Interrupts a suffered: (t, interrupter, interrupt skill, skill interrupted, its target, cast ms)."""
        return [(i[0] / 10, i[1], self.sname(i[2]), self.sname(i[4]), i[5], i[6]) for i in (self.m.o.get("interrupts") or [])
                if i[3] == a and t0 * 10 <= i[0] <= t1 * 10]

    # ---- the questions
    def position(self, a, t0, t1):
        """Out of position? Per second: nearest allied healer (other than itself), allies and enemies within casting range,
        nearest enemy, and whether it was its team's closest player to the enemy."""
        own = [b for b in self.players(self.m.team(a)) if b != a]; foes = self.enemies(a)
        rows = []
        for t in range(int(t0), int(t1) + 1):
            if not self.alive(a, t): continue
            dh = [self.dist(a, b, t) for b in own if b in self.healers and self.alive(b, t)]
            dh = [d for d in dh if d is not None]
            al = sum(1 for b in own if self.alive(b, t) and (self.dist(a, b, t) or 1e9) <= CAST_R)
            de = [d for d in (self.dist(a, b, t) for b in foes if self.alive(b, t)) if d is not None]
            en = sum(1 for d in de if d <= CAST_R)
            mine = min(de) if de else None
            closer = sum(1 for b in own if self.alive(b, t) and (min([d for d in (self.dist(b, f, t) for f in foes if self.alive(f, t)) if d is not None] or [1e9]) < (mine or 0)))
            rows.append({"t": t, "healer": min(dh) if dh else None, "allies": al, "enemies": en, "enemy": mine, "front": closer == 0})
        if not rows: return {"answer": "unclear", "why": "no positions recorded"}
        def med(k, L=rows):
            v = [r[k] for r in L if r[k] is not None]
            return statistics.median(v) if v else None
        last = rows[-6:]
        meas = {"healer_dist_median": med("healer"), "healer_dist_last5s": statistics.median([r["healer"] for r in last if r["healer"] is not None] or [0]),
                "out_of_healer_range_share": round(sum(1 for r in rows if r["healer"] is None or r["healer"] > CAST_R) / len(rows), 2),
                "allies_in_range_median": med("allies"), "enemies_in_range_median": med("enemies"),
                "nearest_enemy_median": med("enemy"), "front_share": round(sum(r["front"] for r in rows) / len(rows), 2)}
        # the last seconds (Denning, after batch 9: a ranged spike that closes in only for the last seconds read "not in
        # position" from the window's median); every tested length, the chosen one (position_window()) is judged on
        for n in POS_WINDOWS:
            L = rows[-(n + 1):]
            meas[f"last{n}s"] = {"healer_dist": med("healer", L), "nearest_enemy": med("enemy", L), "enemies_in_range": med("enemies", L),
                                 "allies_in_range": med("allies", L), "front_share": round(sum(r["front"] for r in L) / len(L), 2)}
        return {"measures": meas, "rows": rows}

    def prots(self, a, t0, t1):
        """Prots and heals on it: when each came against the burst, and what each could act on."""
        dmg = self.damage_on(a, t0, t1)
        tot = sum(d[3] for d in dmg) or 1
        att = sum(d[3] for d in dmg if self.is_attack(self.hit_skill(d[1], d[0], d[2]), d[4]))
        ign = sum(d[3] for d in dmg if d[4] == "armor_ignoring")
        kd_n = len(self.kds_on(a, t0, t1))
        # first big hit: the start of the 2 s with the most damage
        burst_t, burst = None, 0
        for i, d in enumerate(dmg):
            s = sum(x[3] for x in dmg[i:] if x[0] <= d[0] + 2)
            if s > burst: burst, burst_t = s, d[0]
        own = set(self.players(self.m.team(a)))
        got = []
        for c in self.casts():
            if c[0] not in own or c[5] != a or not (t0 <= c[2] <= t1): continue
            sd = self.sdata(c[1]); causes = sd.get("causes") or []
            if not (set(causes) & {"Block", "Damage Reduction", "Knockdown Immunity", "Healing"}): continue
            kind = ("block" if "Block" in causes else "reduce" if "Damage Reduction" in causes else
                    "kd immunity" if "Knockdown Immunity" in causes else "heal")
            acts_on = {"block": att / tot, "reduce": 1.0, "kd immunity": 1.0 if kd_n else 0.0, "heal": 1.0}[kind]
            when = ("pre-prot" if burst_t is not None and c[2] < burst_t else
                    "reaction" if burst_t is not None and c[2] <= burst_t + 1.5 else "late" if burst_t is not None else "no burst")
            got.append({"t": round(c[2], 1), "by": self.name(c[0]), "skill": self.sname(c[1]), "kind": kind, "outcome": c[4],
                        "when": when, "acts_on_share": round(acts_on, 2)})
        # ready prots on allied healers in range, never used on it
        unused = []
        for h in own:
            if h == a or h not in self.healers or not self.alive(h, t1 - 1): continue
            bar = [self.sname(s) for s in (self.m.A[h].get("bar") or []) if s]
            for sk in bar:
                sd = skilldata().get(sk) or {}
                if not (set(sd.get("causes") or []) & {"Block", "Damage Reduction"}) or "allies" not in (sd.get("target") or ""): continue
                used = [c for c in self.casts() if c[0] == h and self.sname(c[1]) == sk and c[2] <= t1]
                last = max([c[2] for c in used], default=-99)
                ready = (burst_t or t1) - last >= _act(sd.get("recharge"))
                inrange = (self.dist(a, h, burst_t or t1) or 1e9) <= CAST_R
                on_it = any(c[5] == a and (burst_t or t1) - 2 <= c[2] <= t1 for c in used)
                busy = [f"{self.sname(c[1])} on {self.name(c[5]) if c[5] is not None else '-'}" for c in self.casts()
                        if c[0] == h and (burst_t or t1) - 1 <= c[2] <= t1]
                if ready and inrange and not on_it:
                    unused.append({"healer": self.name(h), "skill": sk, "busy_with": busy[:3]})
        # each knockdown: was knockdown immunity on it, and which allied healer had it ready and in range
        kd_rows = []
        for tk, src, sk in self.kds_on(a, t0, t1):
            imm = [sk2 for sk2, sd in skilldata().items() if "Knockdown Immunity" in (sd.get("causes") or []) and self.has(a, "e", sk2, tk)]
            ready = []
            for h in own:
                if h not in self.healers or not self.alive(h, tk): continue
                for sid in (self.m.A[h].get("bar") or []):
                    sd = self.sdata(sid)
                    if not sid or "Knockdown Immunity" not in (sd.get("causes") or []): continue
                    tgt = sd.get("target") or ""
                    if h == a and "other" in tgt: continue          # e.g. Aura of Stability: other allies only
                    if tk - self.last_use(h, sid, tk) >= _act(sd.get("recharge")) and (h == a or (self.dist(a, h, tk) or 1e9) <= CAST_R):
                        ready.append(f"{self.name(h)} {self.sname(sid)}")
            prev = [x for x in self.m.o.get("effects", []) if x[2] == "e" and x[5] == a and x[0] is not None and x[0] <= tk * 10
                    and "Knockdown Immunity" in (self.sdata(x[3]).get("causes") or [])]
            last = max(prev, key=lambda x: x[0]) if prev else None
            kd_rows.append({"t": clock(tk), "by": self.name(src), "skill": sk, "immunity_up": bool(imm), "ready_in_range": ready,
                            "last_immunity": (f"{self.sname(last[3])} by {self.name(last[4])} {clock(last[0] / 10)} to "
                                              f"{clock(last[1] / 10) if last[1] else '?'}") if last else None})
        meas = {"burst_2s": round(burst), "burst_at": clock(burst_t) if burst_t is not None else None,
                "damage": round(tot), "attack_share": round(att / tot, 2), "armor_ignoring_share": round(ign / tot, 2),
                "knockdowns": kd_n, "prots_cast": sum(1 for g in got if g["kind"] != "heal"),
                "prots_landed": sum(1 for g in got if g["kind"] != "heal" and g["outcome"] == "finished"),
                "reaction_prots": sum(1 for g in got if g["kind"] != "heal" and g["when"] in ("pre-prot", "reaction") and g["outcome"] == "finished")}
        meas["self_prots"] = sum(1 for g in got if g["kind"] != "heal" and g["by"] == self.name(a))
        meas["teammate_prots"] = sum(1 for g in got if g["kind"] != "heal" and g["by"] != self.name(a))
        return {"measures": meas, "cast": got, "ready_unused": unused, "knockdowns": kd_rows}

    def monk_pressure(self, tm, t0, t1):
        """Interrupts, knockdowns, Daze and hexes on the team's healers; casts started against finished."""
        hs = [h for h in self.players(tm) if h in self.healers]
        mins = max((t1 - t0) / 60, 1 / 60)
        cs = [c for c in self.casts() if c[0] in hs and t0 <= c[2] <= t1]
        ir = [c for c in cs if c[4] == "interrupted"]
        daze = [x for h in hs for x in self.conds_on(h, t0, t1) if x[2] == "dazed"]
        kd = [k for h in hs for k in self.kds_on(h, t0, t1)]
        hexes = [x for h in hs for x in self.effects_on(h, "h", t0, t1)]
        meas = {"healers": len(hs), "interrupts_per_min": round(len(ir) / mins, 1), "interrupted": len(ir),
                "casts": len(cs), "finished_share": round(sum(1 for c in cs if c[4] == "finished") / len(cs), 2) if cs else None,
                "dazed": len(daze), "knockdowns": len(kd), "hexes": len(hexes)}
        detail = [f"{clock(i[0])} {self.name(h)} {i[3]} by {self.name(i[1])} {i[2]}" for h in hs for i in self.intr_on(h, t0, t1)]
        detail += [f"{clock(x[0])} {self.name(h)} hexed: {x[3]} by {self.name(x[2])}" for h in hs for x in self.effects_on(h, "h", t0, t1)]
        detail += [f"{clock(x[0])} {self.name(h)} Dazed by {self.name(x[1])}" for h in hs for x in self.conds_on(h, t0, t1) if x[2] == "dazed"]
        return {"measures": meas, "interrupted": detail}

    def sets_damage(self, tm, t0, t1, who=None):
        """Damage taken while holding a set without a shield and not casting, and what a shield would have stopped."""
        out = {}
        for a in (who or self.players(tm)):
            tot = off = off_ar = 0
            for t, src, sid, n, kind in self.damage_on(a, t0, t1):
                tot += n
                sh = self.shield(a, t)
                if sh is False and not self.casting_at(a, t):
                    off += n
                    if kind != "armor_ignoring": off_ar += n
            has_shield = any("Shield" in s["label"] for s in self.sets.get(a, []))
            if tot: out[self.name(a)] = {"taken": round(tot), "off_shield_not_casting": round(off), "shield_would_stop": round(off_ar * SHIELD_CUT),
                                         "has_shield_set": has_shield}
        tot = sum(v["taken"] for v in out.values()) or 1
        meas = {"taken": round(tot), "off_shield_share": round(sum(v["off_shield_not_casting"] for v in out.values() if v["has_shield_set"]) / tot, 2),
                "shield_would_stop": sum(v["shield_would_stop"] for v in out.values() if v["has_shield_set"])}
        return {"measures": meas, "players": out}

    def output(self, tm, t0, t1):
        """The team's damage on enemy players: per second, concentration, armor-ignoring share, spikes landed."""
        dmg = [(e[0] / 10, e[2], e[3], e[5] or 0, e[6] if len(e) > 6 else None) for e in self.events(t0, t1, {"dm"})
               if e[2] in self.m.PL and self.m.team(e[2]) == tm and e[3] in self.m.PL and self.m.team(e[3]) != tm and (e[5] or 0) > 0]
        secs = max(t1 - t0, 1); tot = sum(d[3] for d in dmg)
        by_t = collections.Counter(); by_src = collections.Counter()
        for d in dmg: by_t[d[2]] += d[3]; by_src[d[1]] += d[3]
        spikes = 0
        for tgt in by_t:
            L = sorted((d[0], d[3]) for d in dmg if d[2] == tgt); last = -99
            for i, (t, _) in enumerate(L):
                if t - last >= 6 and sum(v for tt, v in L[i:] if tt <= t + 3) >= 400: spikes += 1; last = t
        meas = {"dps": round(tot / secs, 1), "top_target_share": round(by_t.most_common(1)[0][1] / tot, 2) if tot else None,
                "armor_ignoring_share": round(sum(d[3] for d in dmg if d[4] == "armor_ignoring") / tot, 2) if tot else None,
                "spikes_400_in_3s": spikes, "dealers": sum(1 for v in by_src.values() if v >= 0.1 * tot)}
        return {"measures": meas, "targets": [(self.name(k), round(v)) for k, v in by_t.most_common(4)],
                "dealers": [(self.name(k), round(v)) for k, v in by_src.most_common(5)]}

    def peel(self, a, t0, t1, attackers=None):
        """What the victim's team did to the players hitting it."""
        if attackers is None:
            c = collections.Counter()
            for _, src, _, n, _ in self.damage_on(a, t0, t1): c[src] += n
            for _, src, _ in self.conds_on(a, t0, t1):
                if src in self.m.PL: c[src] += 1
            attackers = [k for k, v in c.items() if v >= 30]
        own = set(self.players(self.m.team(a))) - {a}
        out = {}
        for x in attackers:
            hits = [e for e in self.events(t0, t1, {"dm"}) if e[2] in own and e[3] == x and (e[5] or 0) > 0]
            conds = [c for c in self.conds_on(x, t0, t1) if c[2] in SNARES and c[1] in own]
            irs = self.intr_on(x, t0, t1)
            kd = self.kds_on(x, t0, t1)
            hx = [h for h in self.effects_on(x, "h", t0, t1) if h[2] in own]
            touched = sorted({e[0] / 10 for e in hits} | {c[0] for c in conds} | {i[0] for i in irs} | {k[0] for k in kd} | {h[0] for h in hx})
            free = 0; prev = t0
            for t in touched + [t1]:
                free = max(free, t - prev); prev = t
            near = [d for d in (self.dist(x, b, t1 - 2) for b in own if b not in self.healers and self.alive(b, t1 - 2)) if d is not None]
            out[self.name(x)] = {"damage_taken": round(sum(e[5] for e in hits)), "snares_blind_weakness": [c[2] for c in conds],
                                 "interrupted": len(irs), "knocked_down": len(kd), "hexed": len(hx),
                                 "longest_free_s": round(free, 1), "nearest_own_non_healer": round(min(near)) if near else None}
        # peel = something that cut the attacker's output: a snare, Blind or Weakness, an interrupt, a knockdown or a hex
        # from the victim's team (damage on the attacker is reported but is not peel by itself)
        meas = {"attackers": len(out), "pressured": sum(1 for v in out.values() if v["snares_blind_weakness"] or v["interrupted"] or v["knocked_down"] or v["hexed"]),
                "longest_free_s": max([v["longest_free_s"] for v in out.values()], default=None)}
        return {"measures": meas, "attackers": out}

    def casting(self, a, t0, t1):
        """Every cast it started: outcome, whether a ready enemy interrupt was in range, whether it was Dazed."""
        foes = self.enemies(a); rows = []
        intr = {}
        for f in foes:
            for sid in (self.m.A[f].get("bar") or []):
                sd = self.sdata(sid)
                if sid and "Interrupt" in (sd.get("causes") or []): intr.setdefault(f, []).append((sid, sd))
        self.casts()
        for c in self._by_agent.get(a, ()):
            if not (t0 <= c[2] <= t1): continue
            t = c[2]
            dazed = self.has(a, "c", "dazed", t)
            ready = []
            for f, L in intr.items():
                if not self.alive(f, t): continue
                d = self.dist(a, f, t)
                if d is None: continue
                for sid, sd in L:
                    rng = self.bow_range(f, t) if "Bow" in (sd.get("type") or "") else CAST_R
                    last = self.last_use(f, sid, t - .01)
                    if d <= rng and t - last >= _act(sd.get("recharge")): ready.append(f"{self.name(f)} {self.sname(sid)}")
            rows.append({"t": round(t, 1), "skill": self.sname(c[1]), "activation": cast_s(self.sdata(c[1])),
                         "outcome": c[4], "dazed": dazed, "ready_interrupts": ready})
        risky = [r for r in rows if r["ready_interrupts"]]
        n = len(rows) or 1
        meas = {"casts": len(rows), "interrupted_share": round(sum(1 for r in rows if r["outcome"] == "interrupted") / n, 2),
                "cancelled_share": round(sum(1 for r in rows if r["outcome"] == "cancelled") / n, 2),
                "dazed_share": round(sum(1 for r in rows if r["dazed"]) / n, 2),
                "interrupted": sum(1 for r in rows if r["outcome"] == "interrupted"),
                "hit_while_dazed": sum(1 for r in rows if r["outcome"] == "hit while Dazed"),
                "cancelled": sum(1 for r in rows if r["outcome"] == "cancelled"),
                "into_ready_interrupt": len(risky), "while_dazed": sum(1 for r in rows if r["dazed"]),
                "cancelled_when_threatened": sum(1 for r in risky if r["outcome"] == "cancelled")}
        return {"measures": meas, "casts": rows}

    def disruption(self, a, t0, t1):
        """Defensive or offensive play by a disrupting player (Denning, 2026-11-07, for Mesmers: defensive = interrupting
        offensive skills and casting on the enemy midline and frontline; offensive = interrupting the enemy monks). Counts
        a's interrupts landed and a's casts aimed at an enemy in the window, split by the target's line (healer against
        midline or frontline). defensive_share = the midline/frontline share of both together (None if a did neither)."""
        foe = 3 - self.m.team(a)
        def cls(b): return "healer" if b in self.healers else "mid/front"
        intr = collections.Counter(cls(i[3]) for i in (self.m.o.get("interrupts") or [])
                                   if i[1] == a and i[3] in self.m.PL and self.m.team(i[3]) == foe and t0 * 10 <= i[0] <= t1 * 10)
        casts = collections.Counter(cls(c[5]) for c in self.casts()
                                    if c[0] == a and t0 <= c[2] <= t1 and c[5] in self.m.PL and self.m.team(c[5]) == foe)
        n = sum(intr.values()) + sum(casts.values())
        return {"interrupts": dict(intr), "casts_on_enemies": dict(casts),
                "defensive_share": round((intr["mid/front"] + casts["mid/front"]) / n, 2) if n else None, "actions": n}

    def conditions(self, a, t0, t1):
        """Each condition put on it: by whom, from how far, was the attacker pressured, the victim's set and position,
        and whether it was removed."""
        own = set(self.players(self.m.team(a)))
        bar = {self.sname(s) for s in (self.m.A[a].get("bar") or []) if s}
        own_removal = sorted(s for s in bar if "Condition" in ((skilldata().get(s) or {}).get("removes") or []))
        rows = []
        for t, end, src, name, how in self.effects_on(a, "c", t0, t1):
            if not name: continue
            rem = [c for c in self.casts() if c[0] in own and c[5] == a and t <= c[2] <= t1 + 1
                   and "Condition" in (self.sdata(c[1]).get("removes") or [])]
            by = [f"{clock(c[2])} {self.name(c[0])} {self.sname(c[1])} ({c[4]})" for c in rem]
            # removed = a removal finished within a second of the condition ending (the replay does not say why it ended)
            removed = [end] if end is not None and any(c[4] == "finished" and abs((c[3] or c[2]) - end) <= 1.0 for c in rem) else []
            pres = self.peel(a, t - 6, t, [src]) if src in self.m.PL else None
            hl = [d for d in (self.dist(a, h, t) for h in own if h in self.healers and h != a and self.alive(h, t)) if d is not None]
            rows.append({"t": round(t, 1), "condition": name, "by": self.name(src) if src in self.m.PL else "?",
                         "range": round(self.dist(a, src, t)) if src in self.m.PL and self.dist(a, src, t) else None,
                         "attacker_pressured_6s": (list(pres["attackers"].values())[0] if pres and pres["attackers"] else None),
                         "victim_shield": self.shield(a, t), "victim_casting": self.casting_at(a, t),
                         "nearest_allied_healer": round(min(hl)) if hl else None,
                         "removed_after_s": round(removed[0] - t, 1) if removed else None, "ended": f"{clock(end)} ({how})" if end is not None else None,
                         "removal_casts": by})
        return {"measures": {"conditions": len(rows), "removed": sum(1 for r in rows if r["removed_after_s"] is not None),
                             "own_removal_on_bar": own_removal}, "rows": rows}


# ---- benchmarks: the same measurements in every stored replay, by role group
def _bench_match(rid):
    F = Forensics(rid); m = F.m; out = collections.defaultdict(lambda: collections.defaultdict(list))
    end = int(m.o["meta"].get("match_length_s") or max(F.T) / 10)
    for a in m.PL:
        g = role_group(m, a)
        foes = F.enemies(a); own = [b for b in F.players(m.team(a)) if b != a]
        for t in range(10, end, 3):
            if not F.alive(a, t): continue
            de = [d for d in (F.dist(a, b, t) for b in foes if F.alive(b, t)) if d is not None]
            if not de or min(de) > 1500: continue            # only seconds in a fight
            dh = [d for d in (F.dist(a, b, t) for b in own if b in F.healers and F.alive(b, t)) if d is not None]
            if dh: out[g]["healer_dist"].append(min(dh))
            out[g]["nearest_enemy"].append(min(de))
            out[g]["enemies_in_range"].append(sum(1 for d in de if d <= CAST_R))
            out[g]["allies_in_range"].append(sum(1 for b in own if F.alive(b, t) and (F.dist(a, b, t) or 1e9) <= CAST_R))
    # which last-seconds window explains deaths best: each death's last N s against moments the same player was in a
    # fight and didn't die in the next 15 s (sampled every 9 s), nearest enemy and enemies in casting range
    dmap = collections.defaultdict(list)
    for e in m.o["ev"]:
        if e[1] == "dt" and e[2] in m.PL: dmap[e[2]].append(e[0] / 10)
    for a in m.PL:
        foes = F.enemies(a); dts = [x for x in dmap[a] if 10 < x < end]
        def lastn(t, n):
            ne, er = [], []
            for tt in range(int(t) - n, int(t) + 1):
                if not F.alive(a, tt): continue
                de = [d for d in (F.dist(a, b, tt) for b in foes if F.alive(b, tt)) if d is not None]
                if de: ne.append(min(de)); er.append(sum(1 for d in de if d <= CAST_R))
            return (statistics.median(ne), statistics.median(er)) if ne else None
        for t in dts:
            for n in POS_WINDOWS:
                v = lastn(t - 0.5, n)
                if v: out["position_test"][f"death_{n}"].append(v)
        for t in range(20, end - 15, 9):
            if not F.alive(a, t) or any(t <= x <= t + 15 for x in dts): continue
            de = [d for d in (F.dist(a, b, t) for b in foes if F.alive(b, t)) if d is not None]
            if not de or min(de) > 1500: continue
            for n in POS_WINDOWS:
                v = lastn(t, n)
                if v: out["position_test"][f"control_{n}"].append(v)
    # per 20 s window: monk pressure, team output, off-shield damage, casting into ready interrupts
    for tm in F.tag:
        for t0 in range(20, end - 20, 20):
            mp = F.monk_pressure(tm, t0, t0 + 20)["measures"]
            if mp["casts"]: out["team"]["healer_interrupts_per_min"].append(mp["interrupts_per_min"])
            o = F.output(tm, t0, t0 + 20)["measures"]
            if o["dps"] > 5:
                out["team"]["dps"].append(o["dps"])
                if o["top_target_share"] is not None: out["team"]["top_target_share"].append(o["top_target_share"])
            sd = F.sets_damage(tm, t0, t0 + 20)["measures"]
            if sd["taken"] > 200: out["team"]["off_shield_share"].append(sd["off_shield_share"])
    for a in m.PL:
        g = role_group(m, a)
        if a in F.healers:
            for t0 in range(0, end - 20, 20):
                c = [x for x in F.casts() if x[0] == a and t0 <= x[2] < t0 + 20]
                if len(c) < 3: continue
                n = len(c)
                out[g]["casts_interrupted_share"].append(sum(1 for x in c if x[4] == "interrupted") / n)
                out[g]["casts_cancelled_share"].append(sum(1 for x in c if x[4] == "cancelled") / n)
                out[g]["casts_dazed_share"].append(sum(1 for x in c if F.has(a, "c", "dazed", x[2])) / n)
        # peel: for each burst on this player (250+ in 2 s), how pressured its attackers were in the 6 s before
        dmg = F.damage_on(a, 0, end); last = -99
        for i, d in enumerate(dmg):
            if d[0] - last < 6 or sum(x[3] for x in dmg[i:] if x[0] <= d[0] + 2) < 250: continue
            last = d[0]
            p = F.peel(a, d[0] - 6, d[0] + 2)["measures"]
            if p["attackers"]: out[g]["peel_share"].append(p["pressured"] / p["attackers"])
            pr = F.prots(a, d[0] - 3, d[0] + 3)["measures"]
            out[g]["reaction_prot"].append(1.0 if pr["reaction_prots"] else 0.0)
    # pressure beyond damage (Denning, session 4u; pressure.py), per WINDOW s with the player alive and near enemies:
    # degen on it, its kiting; per team: its healers' disabled skill-seconds and cast prevention
    import pressure as PR
    pr_ = PR.record(rid)
    for a in m.PL:
        g = role_group(m, a)
        for t0 in range(10, end - WINDOW, WINDOW):
            t1 = t0 + WINDOW
            if not F.alive(a, t1): continue
            out[g]["degen_pip_secs"].append(round(sum(p * PR._overlap(s0, s1, t0, t1) for s0, s1, p, c, tg in pr_["degen"] if tg == a), 1))
            out[g]["kited_s"].append(sum(1 for x in pr_["kite"].get(a, ()) if t0 <= x <= t1) + sum(1 for x in pr_["prekite"].get(a, ()) if t0 <= x <= t1))
    for tm in F.tag:
        hs = [b for b in F.players(tm) if b in F.healers]
        for t0 in range(10, end - WINDOW, WINDOW):
            t1 = t0 + WINDOW
            out["team"]["healers_disabled_skill_secs"].append(round(sum(v for tt, src, tg, v, _ in pr_["disable"] if tg in hs and t0 <= tt <= t1), 1))
            out["team"]["healers_castprev_secs"].append(round(sum(PR._overlap(s0, s1, t0, t1) for s0, s1, c, tg, tr, _ in pr_["castprev"] if tg in hs), 1))
    return {g: dict(v) for g, v in out.items()}


def build_bench():
    import subprocess
    from common import pool as Pool
    ids = __import__("common").replay_ids()
    allv = collections.defaultdict(lambda: collections.defaultdict(list))
    with Pool(os.cpu_count() or 2) as p:
        for r in p.imap_unordered(_bench_match, ids):
            for g, d in r.items():
                for k, v in d.items(): allv[g][k] += v
    pt = allv.pop("position_test", {})
    pw = _position_auc(pt)
    q = lambda L: {str(p): round(statistics.quantiles(L, n=100, method="inclusive")[p - 1], 2) for p in (10, 20, 50, 80, 90)} if len(L) >= 20 else None
    res = {"about": "Forensics benchmarks: percentiles of each measurement by role group over every stored replay "
                    "(positions sampled every 3 s while an enemy is within 1,500; team measures per 20 s window; peel and "
                    "reaction prots per burst of 250+ damage in 2 s). Rebuilt by forensics.py bench.",
           "matches": len(ids), "position_window": pw,
           "groups": {g: {k: {"n": len(v), "p": q(v), "mean": round(statistics.mean(v), 3)} for k, v in d.items() if v}
                      for g, d in allv.items()}}
    os.makedirs(os.path.dirname(BENCH), exist_ok=True)
    json.dump(res, open(BENCH, "w"), indent=1)
    return res


def _position_auc(pt):
    """For each tested window: how well the last N s separate deaths from fight moments without one (AUC: the chance
    a death's reading is worse than a moment's; closer nearest enemy, more enemies in casting range), averaged over
    the two measures. The highest is chosen."""
    def auc(pos, neg):
        if not pos or not neg: return None
        neg = sorted(neg); import bisect
        tot = sum(bisect.bisect_left(neg, x) + 0.5 * (bisect.bisect_right(neg, x) - bisect.bisect_left(neg, x)) for x in pos)
        return tot / (len(pos) * len(neg))
    res = {}
    for n in POS_WINDOWS:
        dth, ctl = pt.get(f"death_{n}") or [], pt.get(f"control_{n}") or []
        a1 = auc([-x[0] for x in dth], [-x[0] for x in ctl]); a2 = auc([x[1] for x in dth], [x[1] for x in ctl])
        if a1 is None or a2 is None: continue
        res[str(n)] = {"deaths": len(dth), "moments": len(ctl), "auc_nearest_enemy": round(a1, 3), "auc_enemies_in_range": round(a2, 3),
                       "auc": round((a1 + a2) / 2, 3)}
    chosen = int(max(res, key=lambda k: res[k]["auc"])) if res else POS_DEFAULT
    return {"chosen_s": chosen, "tested": res, "about": "seconds before a death that position is judged on: the window whose "
            "nearest enemy and enemies in casting range best separate deaths from fight moments without one (AUC)"}


def position_window():
    return int((bench().get("position_window") or {}).get("chosen_s") or POS_DEFAULT)


_B = None
def bench():
    global _B
    if _B is None: _B = json.load(open(BENCH)) if os.path.exists(BENCH) else {"groups": {}}
    return _B


def place(group, key, v):
    """Where v falls for that role group: (percentile band text, low/mid/high) or (None, None) without a benchmark."""
    b = (bench()["groups"].get(group) or {}).get(key) or (bench()["groups"].get("team") or {}).get(key)
    if v is None or not b or not b.get("p"): return None, None
    p = {int(k): x for k, x in b["p"].items()}
    lo, hi = p[BENCH_CUT[0]], p[BENCH_CUT[1]]
    band = "low" if v < lo else "high" if v > hi else "usual"
    pct = next((f"below the {k}th percentile" for k in (10, 20, 50) if v < p[k]), None) or \
          next((f"above the {k}th percentile" for k in (90, 80, 50) if v > p[k]), "around the median")
    return f"{pct} for {group} (median {p[50]:g}, n {b['n']})", band


# ---- one death, every question
def death(rid, tag, role, t, F=None):
    F = F or Forensics(rid)
    a = F.role_of(tag, role)
    if a is None: return {"error": f"no {tag} {role}"}
    g = role_group(F.m, a); tm = F.m.team(a); foe = 3 - tm if tm in (1, 2) else None
    t0 = t - WINDOW
    pos = F.position(a, t0, t); pr = F.prots(a, t0, t); mp = F.monk_pressure(tm, t0, t)
    sd = F.sets_damage(tm, t0, t); out = F.output(foe, t0, t); own_out = F.output(tm, t0, t)
    pe = F.peel(a, t0, t); ca = F.casting(a, t0, t); co = F.conditions(a, t0, t)
    ans = {}
    # position
    pm = pos.get("measures", {})
    n = position_window(); ln = pm.get(f"last{n}s") or {}
    ph, bh = place(g, "healer_dist", ln.get("healer_dist")); pe_, be = place(g, "nearest_enemy", ln.get("nearest_enemy"))
    pn, bn = place(g, "allies_in_range", ln.get("allies_in_range"))
    flags = [bh == "high", be == "low", bn == "low", (ln.get("front_share") or 0) >= 0.5]
    ans["position"] = {"q": "Out of position?", "answer": "yes" if sum(flags) >= 2 else "partly" if sum(flags) == 1 else "no",
                       "judged_on_last_s": n, "measures": pm,
                       "placed": {f"healer_dist_last{n}s": ph, f"nearest_enemy_last{n}s": pe_, f"allies_in_range_last{n}s": pn},
                       "window_context": {"nearest_enemy_median": pm.get("nearest_enemy_median"), "allies_in_range_median": pm.get("allies_in_range_median"),
                                          "healer_dist_median": pm.get("healer_dist_median")}}
    # prots
    m = pr["measures"]
    right = [c for c in pr["cast"] if c["kind"] != "heal"]
    wrong = [c for c in right if c["acts_on_share"] < 0.5]
    rp = ((bench()["groups"].get(g) or {}).get("reaction_prot") or {}).get("mean")
    ans["prots"] = {"q": "Did it get prots, on time, and the right ones?",
                    "placed": f"bursts on a {g} get a pre-prot or reaction prot {rp:.0%} of the time" if rp is not None else None,
                    "answer": (("no prots" if not right else "late or interrupted" if not m["reaction_prots"] else
                                "partly the wrong kind" if wrong else "yes")
                               + f" ({m['teammate_prots']} from teammates, {m['self_prots']} self; {m['prots_landed']} of {m['prots_cast']} landed)"),
                    "measures": m, "cast": pr["cast"], "ready_unused": pr["ready_unused"], "knockdowns": pr["knockdowns"]}
    # monk pressure
    mm = mp["measures"]; pmp, bmp = place("team", "healer_interrupts_per_min", mm["interrupts_per_min"])
    ans["monk_pressure"] = {"q": "Were the healers under interrupt pressure?", "answer": {"high": "yes", "usual": "usual", "low": "no"}.get(bmp, "unclear"),
                            "measures": mm, "placed": pmp, "interrupted": mp["interrupted"]}
    # sets
    sm = sd["measures"]; ps, bs = place("team", "off_shield_share", sm["off_shield_share"])
    ans["sets"] = {"q": "Was the team taking unnecessary damage off its shield sets?", "answer": {"high": "yes", "usual": "usual", "low": "no"}.get(bs, "unclear"),
                   "measures": sm, "placed": ps, "players": sd["players"]}
    # enemy output and own output
    om = out["measures"]; po, bo = place("team", "dps", om["dps"])
    oo = own_out["measures"]; poo, boo = place("team", "dps", oo["dps"])
    ans["enemy_output"] = {"q": "How hard was the killing team hitting?", "answer": bo or "unclear", "measures": om, "placed": po,
                           "targets": out["targets"], "dealers": out["dealers"]}
    ans["own_output"] = {"q": "Was the victim's team's damage performing (pressure that keeps the enemy busy)?",
                         "answer": {"low": "no", "usual": "usual", "high": "yes"}.get(boo, "unclear"), "measures": oo, "placed": poo,
                         "targets": own_out["targets"], "dealers": own_out["dealers"]}
    # peel
    pk = pe["measures"]; share = pk["pressured"] / pk["attackers"] if pk["attackers"] else None
    pp, bp = place(g, "peel_share", share)
    pans = {"low": "no", "usual": "usual", "high": "yes"}.get(bp, "unclear" if share is None else ("no" if share == 0 else "partly"))
    if pans == "yes" and (pk["longest_free_s"] or 0) >= 8: pans = f"partly (controlled, but an attacker was left free for {pk['longest_free_s']} s)"
    if share == 0: pans = "no" + (" (peel on a burst is rare: most bursts on this role get none)" if bp == "usual" else "")
    ans["peel"] = {"q": "Did it get peel?", "answer": pans,
                   "measures": dict(pk, pressured_share=round(share, 2) if share is not None else None), "placed": pp, "attackers": pe["attackers"]}
    # casting
    cm = ca["measures"]
    pi, bi = place(g, "casts_interrupted_share", cm["interrupted_share"]); pc, bc = place(g, "casts_cancelled_share", cm["cancelled_share"])
    pd_, bd = place(g, "casts_dazed_share", cm["dazed_share"])
    ans["casting"] = {"q": "Did it cast into ready interrupts, and cancel?",
                      "answer": ("interrupted far more than usual" if bi == "high" else "usual" if bi == "usual" else "rarely interrupted" if bi == "low" else "unclear")
                                + ("; cancelled less than usual" if bc == "low" else "; cancelled more than usual" if bc == "high" else ""),
                      "measures": cm, "placed": {"interrupted_share": pi, "cancelled_share": pc, "dazed_share": pd_}, "casts": ca["casts"]}
    ans["conditions"] = {"q": "How did the conditions land, and were they removed?", "measures": co["measures"], "rows": co["rows"]}
    # Denning (session 4u, pressure.py): kiting, degen on the victim, disables and cast prevention on its healers
    import pressure as PR
    pr_ = PR.record(rid)
    healers_ = [b for b in F.players(tm) if b in F.healers and b != a]
    kite = sum(1 for x in pr_["kite"].get(a, ()) if t0 <= x <= t); pre = sum(1 for x in pr_["prekite"].get(a, ()) if t0 <= x <= t)
    chased = sum(1 for M, L in pr_["wasted"].items() for x in L if t0 <= x <= t)        # any melee chasing anyone, context
    degen_ps = round(sum(p * PR._overlap(s0, s1, t0, t) for s0, s1, p, c, tg in pr_["degen"] if tg == a), 1)
    dis = round(sum(v for tt, src, tg, v, _ in pr_["disable"] if tg in healers_ and t0 <= tt <= t), 1)
    cp = round(sum(PR._overlap(s0, s1, t0, t) for s0, s1, c, tg, tr, _ in pr_["castprev"] if tg in healers_), 1)
    on = PR.on_player(pr_, a, t - 0.5)
    placed_ = {"degen_pip_secs": place(g, "degen_pip_secs", degen_ps), "kited_s": place(g, "kited_s", kite + pre),
               "healers_disabled_skill_secs": place("team", "healers_disabled_skill_secs", dis),
               "healers_castprev_secs": place("team", "healers_castprev_secs", cp)}
    ans["pressure"] = {"q": "Pressure beyond damage?", "placed": {k: v[0] for k, v in placed_.items()}, "bands": {k: v[1] for k, v in placed_.items()},
                       "measures": {"kited_s": kite, "prekited_s": pre, "degen_pip_secs": degen_ps, "degen_pips_at_death": on["degen_pips_now"],
                                    "healers_disabled_skill_secs": dis, "healers_castprev_secs": cp, "window_s": WINDOW}}
    # energy (R-666, the second aspect: "if the monks in a fight are all out of energy, there is no micro play ... to save the target"): energy.py. The backline
    # monks of his team within reach of him in the seconds before, each one's energy a second before the death (out under 20, R-681) and where the energy of
    # his minute before went (spent, taken by the enemy, came back). What was so, never why he died.
    from common import FIGHT_LINK
    En = F.m.energy()
    if not En.ok: ans["energy"] = {"q": "Were the monks within reach out of energy?", "answer": "not in gvg.report's record of this match (R-672)", "measures": None}
    else:
        u = t - 1
        near = [b for b in F.players(tm) if En.kind(b) == "monk" and any(F.alive(b, v) and (b == a or (F.dist(a, b, v) or 1e9) < FIGHT_LINK) for v in (t - 1, t - 3, t - 5))]
        rows = [dict(who=F.name(b), account=En.account(b, u - 60, u), **{k: v for k, v in x.items() if k in ("lo", "hi", "mid", "out")}) for b in near for x in [En.at(b, u)] if x]
        n, o = len(rows), sum(r["out"] == "yes" for r in rows)
        ans["energy"] = {"q": "Were the monks within reach out of energy?",
                         "answer": "no monk within reach" if not n else "yes, every one" if o == n else f"partly: {o} of {n}" if o else "no",
                         "measures": {"monks": n, "out": o, "possibly_out": sum(r["out"] == "maybe" for r in rows), "line": 20, "scale": "double high (R-668)"}, "rows": rows}
    # healed at all (R-703): healing that landed on him from the start of the burst that killed him, the heals and prots cast on him, and the chances his
    # monks missed (a heal or prot ready, in reach, his hands free, energy, in time to land; busy on a player under pressure is no chance, R-711)
    bt, _how = F.killed_from(a, t)                       # the spike's first big hit, else the start of the pressure on him (R-749; the heaviest 2 s is retired)
    healed = sum(e[5] for e in F.ev if e[1] == "hl" and e[3] == a and e[0] is not None and bt * 10 <= e[0] <= t * 10 and isinstance(e[5], (int, float)))
    kinds = {"heal": is_heal, "prot": is_prot}
    ch = F.chances(a, bt, t, kinds, died=True)
    took = F.taken_in_time(a, bt, kinds, t)              # R-715, R-797: a kind a team mate cast in time is no fault, and is not listed against the monk who held back (as execution.deaths lists them)
    miss = [c for c in ch if c["chance"] and c["kind"] not in took]
    ans["healed"] = {"q": "Was he healed at all while his monks had energy and skills available?",
                     "answer": (f"{round(healed)} healing landed from the start of " + {"spike": "the spike", "pressure": "the pressure that kept him in danger", "neither": "the damage"}[_how] + f" that killed him ({round(t - bt, 1)} s before the death)"
                                + ("; missed: " + "; ".join(f"{c['by']} had {', '.join(c['skills'])} ready ({c['kind']})" for c in miss) if miss else "; no chance missed")
                                + (f"; done in time by a team mate, so no fault (R-715): a {' and a '.join(took)}" if took else "")),
                     "measures": {"healed": round(healed), "burst_s": round(t - bt, 1), "by": _how, "missed": len(miss), "taken": took,
                                  "busy": sum(1 for c in ch if c.get("busy_on")), "out_of_energy": sum(1 for c in ch if c.get("out_of_energy"))}, "rows": ch}
    # gvg.report's own recap of the death (R-636, R-638; checked against the replays, R-707: 680 of 821 deaths have one, every one on a death the
    # replays record, and 92% of the prots it lists are on him in the replays): its healing by source, the prots up, interrupts and knockdowns on him.
    # Shown beside our own reading of the same seconds, never in place of it.
    rc = next((r for r in F.m.extras().o.get("recaps") or [] if r.get("kind") == "death" and r.get("who") == a and abs(r["t"] / 10 - t) <= 2), None)
    if rc is None: ans["recap"] = {"q": "gvg.report's recap of the death", "answer": "none for this death (17% of deaths have none)", "measures": None}
    else:
        nm = lambda x: F.name(x) if x in F.m.PL else f"agent {x}"
        heal_by = collections.Counter()
        for h in rc.get("heal") or []: heal_by[nm(h[0])] += h[3] or 0
        ans["recap"] = {"q": "gvg.report's recap of the death",
                        "answer": (f"healing received {round((rc.get('totals') or {}).get('healing_received_estimate') or 0)}"
                                   + (" (" + ", ".join(f"{k} {round(v)}" for k, v in heal_by.most_common(4)) + ")" if heal_by else "")
                                   + f"; prots up {len(rc.get('prots') or [])}, interrupts on him {len(rc.get('intr') or [])}, knockdowns {len(rc.get('kd') or [])}"),
                        "measures": rc.get("totals"), "rows": {"prots": [[nm(p_[0]), F.sname(p_[1])] for p_ in rc.get("prots") or []],
                                                               "split": rc.get("split")}}
    # his monks' casting this game (R-704, R-666 the first aspect): a whole-game figure (gvg.report's totals have no time), so context, never why he died
    import casting
    if not hasattr(F, "_cast"):
        F._cast = casting.record(F.m, rid)["monks"]
        try: F._cast_bench = json.load(open(casting.BENCH))
        except (OSError, ValueError): F._cast_bench = None
    rows = []
    for b, r in F._cast.items():
        if F.m.team(b) != tm: continue
        p_ = casting.place(F._cast_bench, r, "per_energy") if F._cast_bench else None
        o_ = casting.place(F._cast_bench, r, "over_share") if F._cast_bench else None
        rows.append({"who": F.name(b), "per_energy": r["per_energy"], "placed": p_[0] if p_ else None, "against": p_[2] if p_ else None,
                     "over_share": r["over_share"], "over_placed": o_[0] if o_ else None})
    ans["monk_casting"] = {"q": "How did his monks spend their energy this game (whole game, R-704)?",
                           "answer": "; ".join(f"{x['who']} {x['per_energy']} useful points a point of energy ({x['placed']} among {x['against']})" if x["placed"] else
                                              f"{x['who']}: not placed" for x in rows) or "no backline monk",
                           "measures": {"monks": len(rows)}, "rows": rows}
    ans["victim"] = {"name": F.name(a), "group": g, "set_now": (F.weapon_set(a, t - 1) or {}).get("label")}
    return ans


# What each prot does to the hits that land on the player it is on (R-784, R-785, R-791: his seven kinds; the rule for each skill approved by Denning). Read by
# `execution.prot_would` (what a missed prot would have stopped). A value in quotes is the skill's own figure of that name at its caster's rank (the skill
# data's `prog`); a number is the skill's text. `dur` is how long it stays up. Kinds:
#   block   each attack that lands while it is up is stopped with chance `p` (`first`: it ends at the first block; `only` enchanted: attacks by enchanted
#           foes alone; `armor`: armour too on what gets through; `ends_on_attack`: gone when its holder attacks; `regen`: health regeneration in pips)
#   full    every attack (`attacks`) and every spell cast on him (`spells`) stopped in full
#   next    the next hit negated up to `cap` (`heal`: and the same healed; `needs` hex: only where a hex was on him to remove)
#   each    the same on every hit
#   fatal   the hit that would kill him negated (`heal`: and that much healed)
#   share   every hit cut by `less` per cent and every heal that lands raised by `more` per cent
#   cap     no attack or spell takes more than `share` of his maximum health
#   ramp    `step` less on the first hit, twice that on the second, and so on
#   armor   `armor` more armour against the hits that respect armour (`per_hex`: for each Necromancer hex on him; `no_crit`: no critical hits)
#   flat    every hit cut by `cut` (`end_heal`: healed as it ends)
#   bond    `heal` for each of the next `hits` attacks or spells that does more than `over`
#   onhit   `heal` at the next hit
#   blind   the attacker who strikes him misses `miss` of his attacks for `blind_s` seconds
# `chance` False: counted where it is up, never a missed chance (R-791: Protector's Defense, the shouts and chants). Wards and spirits have no rule (no ward
# area and no spirit position in the replays); Aura of Stability stops no damage (a knockdown stopped, no amount); Vital Weapon is left out.
PROT_RULES = {
    "Guardian": {"kind": "block", "p": .5, "dur": "Duration"},
    "Pensive Guardian": {"kind": "block", "p": .5, "dur": "Duration", "only": "enchanted"},
    "Weapon of Warding": {"kind": "block", "p": .5, "dur": "Duration", "regen": "Health regeneration", "ends_on_attack": True},
    "Shield of Deflection": {"kind": "block", "p": .75, "dur": "Duration", "armor": "+ Armor rating"},
    "Shield Guardian": {"kind": "block", "p": .75, "dur": "Duration", "first": True, "heal": "Healing", "party": True},
    "Magnetic Surge": {"kind": "block", "p": 1.0, "dur": "Duration", "first": True},
    "Aegis": {"kind": "full", "dur": "Duration", "attacks": True, "spells": True},
    "Spell Breaker": {"kind": "full", "dur": "Duration", "spells": True},
    "Reversal of Fortune": {"kind": "next", "cap": "Maximum healing", "dur": 8, "heal": True},
    "Life Sheath": {"kind": "next", "cap": "Maximum healing", "dur": 8, "heal": True},
    "Mark of Protection": {"kind": "each", "cap": "Maximum healing", "dur": 10, "heal": True},
    "Divine Intervention": {"kind": "fatal", "dur": 10, "heal": "Healing"},
    "Judge's Intervention": {"kind": "fatal", "dur": 10},
    "Angelic Bond": {"kind": "fatal", "dur": 10, "heal": "Healing"},
    "Reversal of Damage": {"kind": "next", "cap": "Max damage returned", "dur": 8},
    "Reverse Hex": {"kind": "next", "cap": "Damage reduction", "dur": "Duration", "needs": "hex"},
    "Aura of Faith": {"kind": "share", "less": "% less damage", "more": "% extra Healing", "dur": 3},
    "Protective Spirit": {"kind": "cap", "share": .10, "dur": "Duration"},
    "Shield of Absorption": {"kind": "ramp", "step": 5, "dur": "Duration"},
    "Shield of Regeneration": {"kind": "armor", "armor": "Armor", "regen": "Health regeneration", "dur": "Duration"},
    "Stone Sheath": {"kind": "armor", "armor": "+ Armor rating", "dur": "Duration", "no_crit": True},
    "Convert Hexes": {"kind": "armor", "per_hex": 10, "dur": "Duration"},
    "Resilient Weapon": {"kind": "armor", "armor": 24, "regen": "Health regeneration", "dur": "Duration", "needs": "hex or condition"},
    "Shielding Hands": {"kind": "flat", "cut": "Damage reduction", "dur": 8, "end_heal": "Healing"},
    "Spirit Bond": {"kind": "bond", "heal": "Healing", "over": 50, "hits": 10, "dur": 8},
    "Ballad of Restoration": {"kind": "onhit", "heal": "Health gain", "dur": 10, "chance": False},
    "Weapon of Shadow": {"kind": "blind", "dur": "Duration", "miss": .9, "blind_s": 5},
    "Protector's Defense": {"kind": "block", "p": .75, "dur": "Duration", "chance": False},
    "\"Stand Your Ground!\"": {"kind": "armor", "armor": 24, "dur": "Duration", "chance": False},
    "\"They're on Fire!\"": {"kind": "share", "less": "% less damage", "dur": 10, "chance": False},
}
NO_PROT = {"Ward Against Melee", "Displacement", "Shelter", "Union", "Fertile Season", "Aura of Stability", "Vital Weapon"}     # R-791: left out, or no amount


def prot_rule(sd):
    """The rule of this skill in PROT_RULES, by its name without " (PvP)" (the replays write "Shield Guardian PvP"), or None."""
    return PROT_RULES.get((sd.get("name") or "").replace(" (PvP)", "").replace(" PvP", ""))


# R-813: the skills whose own text disables the skill they interrupt, beside Power Block, Power Lock and Complicate (`Forensics._disables`): True where
# only a spell is disabled. The length is the text's at the interrupter's rank, after the skill's own recharge where the text says "additional".
DISABLE_ON_INTERRUPT = {"Distracting Shot": False, "Disrupting Chop": False, "Disrupting Lunge": False, "Magebane Shot": True, "Disrupting Stab": True, "Simple Thievery": False,
                        "Signet of Distraction": True, "Lyssa's Assault": False, "Psychic Distraction": False}
CUT_S = 0.3                 # R-802: a cast cancelled within this long of the death of the player it was for was cut off by that death (the record's tenths, and the
                            # 0.3 s a death is matched to its kill attempt by)
LATE = "after he died"      # R-797: how a cast ended which finished only after the player it was for had died (beside the record's finished, cancelled, interrupted)


def outcome(c, end=None):
    """How a cast (a row of `Forensics.casts`) ended for the player it was for: the record's own word, or LATE where it finished after he died at end."""
    return LATE if end is not None and c[4] == "finished" and c[3] is not None and c[3] > end + 1e-6 else c[4]


def landed(c, end=None):
    """R-797: did the cast land on the player it was for: it finished, and where he died at end it finished before he died."""
    return outcome(c, end) == "finished"


def can_self(sd):
    """R-796: can the skill be cast on its own caster? Not one for another player (the skill data's target, "other allies": Infuse Health, Heal Other,
    Dwayna's Kiss; or its words, "target other": Aegis)."""
    return not (sd.get("target") or "").lower().startswith("other") and "target other" not in (sd.get("desc") or "").lower()


def is_prot(sd):
    """A prot a player casts on an ally in answer to what is landing on him: a skill with a rule in PROT_RULES that can be a missed chance (R-791: Aegis,
    Life Sheath, Shield of Absorption, Aura of Faith and Spell Breaker among them, which the skill data's causes missed; Spirit Bond, a prot that only
    heals, R-784). A skill with no rule that R-791 leaves out is none; any other (untagged: Xinrae's Weapon, Life Bond) is read from the skill data as
    before and has no amount."""
    r = prot_rule(sd)
    if r is not None: return r.get("chance", True)
    if (sd.get("name") or "").replace(" (PvP)", "").replace(" PvP", "") in NO_PROT: return False
    return bool(set(sd.get("causes") or []) & {"Block", "Damage Reduction"}) and "all" in (sd.get("target") or "").lower()
def is_heal(sd):
    """A heal on an ally: heals, is no prot (Shielding Hands is a prot that heals too) and removes nothing (Dismiss Condition heals only on a removal)."""
    if prot_rule(sd) is not None or not ("Healing" in (sd.get("causes") or []) and "all" in (sd.get("target") or "").lower() and not is_prot(sd)): return False
    d = (sd.get("desc") or "").lower()
    return not (sd.get("removes") or []) or d.find("heal") < d.find("remov")       # Blessed Light heals first; Dismiss Condition heals only on a removal


_AFTER = {}
def heal_after(sd):
    """How long after it lands a heal's own healing comes, by the skill's text: nought for a heal that heals as it lands; for one that heals "when the
    enchantment ends" the seconds the text gives it (Patient Spirit: 2); -1 for an enchantment that heals only as something sets it off ("each time
    target ally attacks or casts a spell": Vigorous Spirit; "the next time ...": Watchful Intervention), which has no set time. Only the caster's
    Divine Favor comes with the cast. His mark on RACK v hdm, 2:11 ("make sure we are not counting the end effect healing unless it falls within the
    window"): until 2026-11-28 a missed Patient Spirit or Vigorous Spirit was read as healing in full as it landed. A prot's own end heal (Shielding
    Hands) is its rule's `end_heal` in PROT_RULES."""
    import re
    k = sd.get("name")
    if k not in _AFTER:
        d = sd.get("desc") or ""
        g = re.search(r"For (\d+) seconds?,.*healed for .{0,40}?when (?:the|this) enchantment ends", d)
        _AFTER[k] = float(g.group(1)) if g else -1.0 if "Enchantment" in (sd.get("type") or "") and re.search(r"(each time|the next time|whenever)\b.*\bhealed", d) else 0.0
    return _AFTER[k]


def lines(ans):
    """Markdown lines for a death's answers."""
    L = []
    v = ans.get("victim", {})
    L.append(f"**{v.get('name')}** ({v.get('group')}), set at death: {v.get('set_now')}")
    for k in ("position", "prots", "healed", "recap", "monk_pressure", "energy", "monk_casting", "sets", "own_output", "enemy_output", "peel", "casting", "conditions", "pressure"):
        if k not in ans: continue
        x = ans[k]
        L.append(f"- **{x['q']}** {x.get('answer', '')}" + (f" ({x['placed']})" if isinstance(x.get('placed'), str) else ""))
        L.append(f"  - measures: {json.dumps(x.get('measures'), ensure_ascii=False)}")
        if isinstance(x.get("placed"), dict):
            for kk, vv in x["placed"].items():
                if vv: L.append(f"  - {kk}: {vv}")
        for key in ("cast", "ready_unused", "knockdowns", "interrupted", "attackers", "targets", "dealers", "rows"):
            if x.get(key):
                L.append(f"  - {key}: {json.dumps(x[key], ensure_ascii=False)[:900]}")
        if k == "casting":
            for c in x["casts"]: L.append(f"  - {c}")
        if k == "sets":
            for n, p in x["players"].items():
                if p["off_shield_not_casting"]: L.append(f"  - {n}: {p}")
    return L


def _t(s):
    mm, ss = s.split(":"); return int(mm) * 60 + float(ss)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["bench"]:
        r = build_bench(); print("benchmarks from", r["matches"], "matches:", ", ".join(r["groups"]))
    elif a[:1] == ["death"]:
        rid = a[1]
        if len(rid) < 36:
            import subprocess
            idx = json.loads(subprocess.check_output(["git", "-C", REPO, "show", "origin/replays:index.json"]))["matches"]
            rid = [k for k in idx if k.startswith(rid)][0]
        print("\n".join(lines(death(rid, a[2], a[3], _t(a[4])))))
    else: print(__doc__)
