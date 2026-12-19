# Definitions: the words as they stand

The current meaning of each word the engine reads, by topic, with the rulings each line rests on. This page is a
consolidation (R-452): `docs/RULINGS.md` stays the record of what Denning decided and when, and it prevails if the two
disagree (this page is then corrected). Replaced in place when a ruling changes a definition; nothing is appended with
a date. Covered: counting players, flags, splits, collapse, the Lord push, the similar cases, the numbers advantage,
energy, degen, execution; the last section says where every ruling no other page cites stands (the review of R-398). *Draft* = Claude's, not ruled. *Open* = waiting on him. *As built* = how the branch measures it.

## Counting players
- A player counts in a fight, on a split or on its defence after 12 s there; less is support, or passing by (R-350,
  R-439). A death there counts at once. A walk through a teleporter and straight back is not being there (R-442). A player away from his
  fight for less than 12 s has not left it (R-579: read to close a numbers
  difference, never to lengthen one). So a numbers difference that only a living player's coming or going makes, for
  12 s or less, is level and is not told (R-583, R-584); nor is any numbers difference of 12 s or less that
  comes from players being elsewhere (R-585). A difference from a kill counts at once, as before (R-552), from the death
  that makes it (Men v Crew: from the death at 24:00, not from 24:26, R-1109).
  On Isle of Jade players walking through the portal during the main fight are part of it on either side (R-575).
  *As built:* on a hall whose teleporters work both ways (Jade, Nomad's) the two ends of one are a step apart for
  who is in which fight. Main teams standing off are not a fight (R-405), so numbers that lie wholly in a stand-off
  are no numbers advantage.
- Who is on a split is who is there at that time, not everyone it ever held (R-439).
- The match is over when the losing team is recorded dying all at once (its Guild Lord dead, or the 28 minutes up),
  some 12 s before the replay stops: those are not deaths, and nothing is told from that second on, nor a base res
  that falls on it (his marks on RACK v hdm 0:22, Men v RACK 19:06 and Men v Crew 27:40). *As built* (`Moments.over`):
  five or more of one team dead within 2 s in the replay's last 20 s.
- A numbers difference is answered for as long as it lasts: a team that stands at first and falls back later has
  fallen back (his marks on HC v hdm 1:00 and Men v Crew 3:38). Its row ends when the numbers do; its job is judged
  a short tail longer (R-424).
- What a fight is, in two parts (R-1111). The second: players are in the same fight when they can influence one
  another, linked player to player: a player is in a fight with everyone he can cast on, ally or enemy, and with everyone
  they can cast on in turn; two fights are separate when nobody in one can influence anybody in the other (R-1110; "can
  cast on" read as within casting range, 1,250, for every profession alike; stored as `fights_now`). His calls of a
  moment are calls of this: HC v cope 1:20, HC's Hammer and cope's Mes/A a fight apart (a push team of one against two,
  cope's 8 Monk from when he is in casting range); Dz v Team 6:28, one fight, Team's six on Dz's Mesmer, Monk 2 and
  Monk 3; players who have not yet arrived, a player running back from his base and a dead one in none (R-1105, R-1110).
  What is told: the fights followed through time, steadied by twelve seconds for joining and leaving (R-350, R-579,
  R-488); a numbers difference that lasts under twelve seconds is not told, because nothing can be done with it
  (R-1111). So HC v cope is told as one fight, 7 v 7, then 7 v 8 from 1:30; a small group fighting apart from the rest
  for twelve seconds or more is a fight of its own, with its own numbers (R-1105).
  *Not built:* the fights switch, round 6, item 1.
- A player counts in one fight only (R-488, R-519). Where the main fight and a split's fight stand within reach of one
  another he is in the one whose players he is hitting or casting on, or who are acting on him; if neither, the one he
  is moving to. *As built:* asked of every player the main fight's numbers and a split's reading both count for 12 s;
  a defender by his trades with the split's players against his trades with the others who stand two or more together
  (one enemy coming alone draws nobody off the defence); a split player by whether the enemies he trades with are
  trading with his own main team; with no trades, by whom he heals or protects, then the players of his side he
  stands with, then the fight he closes on, and failing all that he stays on the split or its defence. Read second by
  second, so that his fight can change; a turn of under 12 s is no turn.
- A split is a decision from when the other team would see it and have to respond (R-510): when its players are
  committed, and can be going for nothing else (R-562). A player who is not defending is committed as he sets out
  ("there is nothing else he could be doing that way"). A defence that goes out after the split it defended, still
  fighting it or not, is committed once its most forward player has passed the last way off to mid; before that it
  could yet turn for its main team, a flag or the front door. One that is in a fight of its own on the enemy's
  ground is told from that fight, though short of the way off (R-563). *As built:* a player who was not defending is told from
  the crossing to the enemy's side, or from 4 s after he left his team when he goes straight across; the row
  says when it reaches their base, their footmen or a defender. Where its team is held in its base, it is told from
  4 s after its player goes out past his own doors, however long he takes to cross (his Classic mark, Men v hold 17:01).
  Players who had come to the defence of an enemy split (still out, or over for 20 s at most) before they joined the
  record are a defence turning into a split: while they are half or more of those on the enemy's ground, it is told
  from the second one of its players has no way off to mid left ahead (`Hall.past_turnoff`, read from the walk on
  every hall; where the back path has none, from the crossing), or from when enemy players have been on it for 12 s
  there (a split fight of its own, R-365), and never if neither comes (Men v hold: 10:40, not the crossing at 10:24).
  Its door is the enemy's door it first comes to; a later phase whose players all start it out in the field, and a
  defence turned split, take the door they come to then (his Classic mark, Men v hold 10:40: by the back).
- The enemy's side begins, on Isle of Solitude, at the stand: each team's half of the field ends there (R-1243). *As built* (`Hall.field_side`, ENGINE_NOTES
  39): a straight line through the stand, square to the line between the two front doors; on every other hall, the shorter walk to a Guild Lord. There a
  split begins once a player is past the main fight (R-1243): one in the main fight is on no split; one clear of it is on a split from when he is past the
  stand, however deep the fight's players are (R-1244: 옷옷옷옷 v cope 0:38; R-1245: One's Dervish, cope v One 0:16 to 0:56). *Not built:* R-1243's second half,
  R-1244 and R-1245; a player in the main fight a little past the stand can still be told on a split.
- Who comes to a split fight and who leaves it are decisions of their own, each kept as its own record and shown in the
  split's row (R-511, R-514): a collapse
  when the defence becomes one more than the split as it then stands, else a join (R-441), also when the player comes
  from the main fight and only makes it even (R-516, "for now"); a leave when the player goes alive. The jobs of a join
  and a leave are drafts. *As built (round 10, ENGINE_NOTES 13):* who turned first is read by place, and the one who
  turned first is judged against the other side as it stood before either came; a player resed where he fell, one who
  never reaches the fight and one held in another fight have not come.
- A player home for his team's flag while a split is in his base (going home for it, at his spawn for it, or carrying
  it) is never a collapse, whatever the numbers: standing with the defenders he is counted with them and told as
  joining (R-1202, with R-441, R-1156, R-430: NwAy v Men 11:48, the 4 v 4; hdm v hook 6:24 and 7:16). *As built* (round 11,
  ENGINE_NOTES 61): so is a defender up from the base res who has been with the defenders 12 s, and one who was at
  home already (the last is Claude's reading; his mark at Men v Apes 1:52, all four a collapse, stands against it for the Dervish, PLAN 8 round 12, item g).
- **Push side, backside, split, main team (R-1216, 15 December; read before the lines below, which are the engine's older order of names).** A team in two groups along the flag
  path or at the front doors is a push side (nearest the enemy base) and a backside: both teams do it, to slow the flagger or catch a monk while damage and monks are
  spread out; nobody splits, joins a split or collapses. It becomes a split when a player of the push ignores the flag and goes for the pit NPCs (stays after the flag has gone, or
  goes past it); footmen and the outside archer taken are part of the push (R-1217). A split is a deliberate play for NPCs or kills, generally by the back door and off the flag path, with distance made from the defence. There need
  not be a main team, and a player may be on neither: moving, or lost. Not built; NwAy v hook 0:16 to 1:56 and HC v cope 1:48 to 2:04 are both pushes.
- **What has to be right (R-1219): a push on the flagger, against the rest.** A split and a main team pushing for NPCs usually want the same thing, NPCs; which of the two is told is
  not worth a build or a risk. By his marks (set 9): in by the back door is a split, NPC hit or not; at the front door with no flagger to push is a split too; on the flagger at the
  front door is a push, until it goes on for NPCs (HC's Ranger, about 1:15; NwAy on hook, about 1:27, once the flagger is dead).
- **Push or split, not clear (R-1249, R-1251; on main 19 December, ENGINE_NOTES 86):** where the engine cannot tell the two apart it says so. A group told as a split by the front door, with somebody who has been on
  their live flagger and nobody yet gone for the pit, a pit NPC or the back door, is "push or split, not clear", and neither team is judged on that part; from the second one of them goes for the NPCs it is a split
  again, if 12 s or more of it are left. It is not a kind of play of its own but the engine's doubt between two. It takes the place of telling such a group as a push, tried whole and then in its narrow part, twice, and failed each time (R-1246, R-1247).
- **Going for the NPCs (R-1221, R-1227).**
  It is hitting pit NPCs from inside the pit or at range from outside it (R-1221). A push generally hits the flagger; one that is aborted may not (BcS's Air Ele); only the players who go on for NPCs have turned, the rest are still the push or the main team (Men's Ranger on hold, One's Dervish). After their flag has gone back, who stays near the flagger and hits him with the pit open is still pushing him; who makes straight for the pit without waiting is a split, even held up by a defender (R-1227). Read only for the mark above, and there a run held up before the pit is not read; not built as a push told from a split.
- **What each one asks of the defence (R-1218).** A push on the flagger can slow him or kill: defend him and help him in; nobody need go back for the pit NPCs, they are not
  threatened. A split wants pit NPCs or kills: it has to be answered. A main team pushing for NPCs is a third thing. A split by the back door may pull back when a flagger
  comes home, for fear that he is really coming to collapse on it. Not built.
- The main team: in an even split, the group on the stand side, responsible for flags; monks only break a tie (R-335,
  R-355). In an uneven divide, the larger part (R-421, R-487). An even divide with both groups on the main flag
  path is a push team (forward, at the enemy's door) and a defence team (at its own), not a main team and a split
  (R-487).
- At an uneven divide the larger part at home is the main team and those who go out are a split (R-487, R-513); a
  team standing in its own pit has not gone round the back.
- A guide to telling a split from a main team, his of 2026-11-17, not a ruling and not to be applied strictly:
  "Splits are almost never going to be in their own base. Mainteams can end up basically anywhere on the map. A small
  group of players in their own base when their mainteam is elsewhere is most likely going to be a defense. A split
  will basically never be in their own base except when they are leaving or returning." *As built* (`main_team`,
  switch `HOME_GUIDE`): a part at home is the main team or a defence, never the split. Where more of a team stand at
  home than in any part away, and the engine's main team is a part away, the part at home becomes the main team;
  where the engine's main team is a part at home and a part away is bigger than all the players at home together,
  that part becomes the main team and those at home are defending; either only after it has stood for 12 s. An even
  divide stays with the flags and the stand side (R-335), and a base that is held in with R-506.
- A main team that goes round the back is still the main team (R-502): when all but two of a team stood together
  and then spread out, the main team is one of its own parts, not the runner and the player with him; five or more
  of its players on the enemy's ground round the back, two more than the part on the front lane, are the main team
  there; and a split is over once two or more of the rest of its team stand with it in a group of five or more.
- A split that grows is still the split; the main team is the part that was the main team (R-1113; hdm v Men 26:10:
  a fifth player joins four at Men's back door, three at home, and it is still hdm's split, now of five).
- Players who leave a base that is held in are a decision for the enemy at once (R-506), and they are the split,
  even as the larger part (R-1112; Apes v cope 6:28: five out by the back, three left at home held in by four of
  cope; cope's return onto the five is a full collapse). The line he has not given: whether any number holding the
  base in makes it so. *Not built yet:* the name's step, round 7 (Fable Analysis 36). *As built:* with the
  enemy's main team (five or more) in the base, the part at home is the main team and those who left are a split
  from the second they leave, when they are as many as those who stay or more.
- His order of the main team's name (R-1129 to R-1133): together (all but two of the team, the dead counted as apart);
  a part round the back is the split, unless the whole team came round the back together (R-1130); the part with the 7
  Monk, the Prot's where there is no 7 Monk or he is dead (R-1131); the flags; size only last (R-1133); no rule of a base
  held in (R-1132, amending R-506). But a split the 7 Monk joins stays a split while the Prot and most of the team are
  at home: the home part is the main team (R-1189, R-1139, R-560; Dz v Team 3:24 to 3:46, RACK v chic 25:20 to 26:54,
  "Both are a split"). The name is a label on the parts and cuts no play (R-1134, R-1189). *As built:* a label stored beside the plays (`Moments.name_label`, the record's
  `name_label`, branch `r8-label`), read by nothing; the plays still use the name of the lines above (R-1134 waits), so today the name does cut plays: a main
  team pushing up in ones and twos is told as a split, with joins and collapses on it (NwAy v hook 0:16 to 1:56, hdm v Men 9:28; batch read 26).
  *Claude's reading of his set 7 answers 7 and 11, with R-421, his to overrule:* a main team that pushes onto the other team's ground is never
  told as a split, nobody joins it and nobody collapses on it. Counted first (PLAN 8 round 12, the split piece).
- A player cannot be in two fights at once, and some are in neither: moving to position with no output (R-488).
  Numbers are told only when they last 12 s; "no clear decision" is an answer (R-488).
- On a split: the players who came with it and stand with it, its back line included; brief support is not one more
  (R-484). A fight between a split and its defenders is told once, in the split (R-483).
- The same 12 s holds for the numbers of every fight: a player who stays 12 s counts from when he arrived; one who
  goes sooner was never a player more (R-449, R-459; review key s1-31). A defender still on a split when the game ends
  counts though under 12 s there (R-459). Joining and leaving are read from movement, not reach alone, and a defender on a
  split player when that player dies counts however briefly (R-464; review key s1-31, s1-15). *As built* (`common.FIGHT_LEAVES`, ENGINE_NOTES 84): a player
  has left from the second he walks away from every enemy in the fight, nobody hitting or casting between them, and from his own team mates who stay in it.
  A team that gives ground together has left nobody and is still in the fight; a man who stands behind his line is in it by reach.
- *As built (one reading, `Moments.linked`, `engaged_in`, `visits`; Claude's draft thresholds):* two players are in the
  same fight within 1,600; or within 2,100 having been within 1,600 in the 6 s either side; or within 2,600 with one
  hitting or casting on the other (a heal does not link them). A player counts from when he first stands 1,000 from
  someone in the fight, acts in it or stands still in reach, to when he last does; a gap of 6 s does not end it. A
  split's defenders are read the same way, without the hold.
- Defending a split is keeping it from what it came for (R-512), and a defender is a player who engages it (his set-5
  marks, 12 December: card 1, two who walk back and never come within casting range defend nothing). A split that holds
  defenders without dying is doing its job. Positions are read against the enemy's positions and aims, not alone
  (R-512). *In the plays (`split_plays`, `defends`):* within reach (1,600), or on his own ground, the split
  on his side of the hall, his walk to his own Lord no longer than the nearest split player's, and nearer to the split
  than to any group of two or more of the attackers' other players. *As built (round 9, ENGINE_NOTES 55):* a play's stretch
  is cut again where its players change though its numbers do not; the play is named by the players of its first part
  with the play's numbers, who met the split; a swap among defenders is a leave and a join, each a row (R-511, R-1110,
  R-1138); a part-run names its carrier alone (R-536). *Stored beside them, read by nothing (the split record's
  `defence_label`, `jobs.defence`; R-496):* engaged is
  within casting range of a living split player; or, inside the one-fight exclusion, his own hit or cast on a split
  player; or landing a heal or a prot on a team mate who is engaged; or standing within casting range of an engaged
  team mate and of none of the attackers' other players; a stay of 12 s from his first reading within casting range or
  hit or cast on the split (a heal or standing with a defender carries a stay on and starts none), or a death in it;
  counted from the stay and,
  before it, from setting out for the split or from standing at home between the split and his Lord (R-512's reading,
  now only for a player who goes on to engage). One who stood at home so, or left a fight with the attackers' other
  players and set out, and never engaged is stored as having come (`came`, not ready).
- A monk, when monks and damage are counted, is a backline monk only; a smiter counts as damage (R-457, R-699). A
  Ritualist is told by his bar: a spear Ritualist is one damage, a healing or protection Ritualist one monk of his
  own side and no damage, the common hybrid (Spirit Light Weapon, Bloodsong) half a damage and half a monk, so
  counts go in halves (R-1074, amending R-457; *not built*, the next round); the hybrid is half a monk only in small fights, not at the main fight unless against a hexway, his working view to be tested (R-1088). A backline monk is told by his bar, never by his party slot (R-698). A Monk with no heal or prot
  skill seen on his bar and no healing in the match is a smite monk (R-925); any other bar that tells neither stops
  the reading.
  *As built:* his elite tells: a Smiting Prayers elite (Word of Censure, Ray of Judgment) is a smite monk whatever
  else he carries, any other Monk elite a backline monk; where no Monk elite was seen, the skills seen.
- For his hypothesis H1 (two damage dead: stay and kill, or run on the 8 monk, rather than run on a damage), "damage"
  is every player who is not a healer (`phases.healer`), Ritualists left out of both sides for now (R-1036; H1 only,
  he confirmed: R-457 and R-699 stand elsewhere). "The 8
  monk" is the slot-8 player only when he is a backline monk by his bar (`common.monk_kind`, R-698): Claude's choice
  (Fable Analysis 11), not a ruling.
  A flag taken by the team's usual flagger is running on a damage when that flagger is a damage dealer by R-1036
  (a Mes/A, say) (R-1037).

## Flags
- A team cannot capture its flag while it holds the stand: it waits for the other team to cap. A flag at the stand
  of the team that holds the stand is in hand, and that team is about a flag and a half ahead (R-482). What it does
  with it is a timing choice: get in position to overcap or keep the player in the fight; in position, cap at once
  or hold and play on with eight without giving up a boost (R-486). The stay: one play over two or three caps,
  where a team turns from "do we run again" to keeping all eight at the stand to kill. It starts at a flag advantage
  the team recognises, not at a cap: the stand held, a back-up flag in hand or near the stand, and their flag wherever
  it is, at home, on its way or about to land at the stand (R-1165, Fable's choice at his word; his "1.5 flags up";
  its figure on R-408's tally is to be measured, not taken as 1.5); one flag up with no next flag up is no stay but both
  teams keeping eight, told as a fight (R-1208, Crew v cope 3:41); a stretch where the eight never held the shape
  is a flicker, not a stay: an end already under way when it formed, or the shape held under 12 s (R-1165). The
  other team picks up, caps and goes back for more while the eight stay and try to kill, giving up the flag lead (often
  the lead itself) for kill threat; overcap at once or near their boost, spare flag in hand or on the ground near the
  stand, alike. It ends when the team sends any player home for a flag, or when it is no longer a solid 8v8 or 8v7 at
  the stand (a split by either team, a Lord push, another play); a kill does not end it; it counts when the other team
  also stays after capping (R-1149, R-1151). It is called off usually because the kills are not coming, and when a team asks whether they
  will come is usually set by the flags: their boost near, or the lead (R-1164; its end is to store who holds the stand,
  the seconds to their boost and its kills against usual). A fight that moves onto their half of the field, the spare flag lying at
  the stand and nobody in their base, is still the stay (R-1162). *As built (round 9, `decisions.stays`, stored beside the
  record of decisions and read by no play, R-496; ENGINE_NOTES 56):* those ends, with a split stored by who sent it and a
  push by either team; one player out to push their runner does not end it; no limit on their flag at the start; one
  ended by an end already under way (inside its own clock) or held under 12 s (R-350, R-1165) is a flicker, kept apart, not a
  stay; an "after our cap" decision whose cap is the cap over inside a stay carries the stay's id (R-546).
- A flag picked up is not a run to answer until its carrier commits to flagging (R-488; built: it leaves the base).
- A flag brought up with the team is not a run (R-505): a team already in its base, with no fight on, walks a flag part
  of the way to its front door, sends nobody back for it, makes no serious attempt to cap and drops it at any
  resistance; it loses nothing, and the enemy has nothing to answer until the flag is capped or pushed for the stand.
  A run needs no player going back: a defender, a resurrected player or a split player on his way home, or a player
  left back for it, runs a flag, because he could be doing something else. *As built:* the carrier and all his team but
  one on their own ground at the pickup, never 12 s without his team or with the enemy's main team in his base, and
  the flag never capped or in the stand or greater stand area.
- When a team leaves to flag, the other team decides: flag again, stay, or double run (R-489).
- Each team has one flag. A pickup held about 3 s is not a run (R-339). A hold is a flag kept in hand, or left at the
  spawn, rather than run or capped: 45 s in the stand or the greater stand area while the enemy holds the stand (R-400,
  R-407).
- A double run is never two players sent to the spawn together; its three forms are in R-305. It takes a second player
  who goes back to run the next flag while the first is still capping; a runner who caps and goes back himself is a
  single run (R-472). Where the second player came from does not matter: one home from a split, whether or not the split goes
  on without him, resed at his base, or home all along, is a second runner when he picks up the next flag sooner than
  the first runner could have (R-1210, hdm v 옷옷옷옷 6:38 and 18:21; R-1211, hook v hold 14:55 to 15:40). The second runner sets off
  before the capper could have got back; he is late when he sets off after the cap (R-1078, amending R-472). It is told from
  when the second player goes back: until then the first run of the pair is a single run (R-485). He has gone back when
  he leaves his team for home, not when he first shifts homeward among them: a team that caps and afterwards sends a
  different player is a single run (R-1199: HC v Team 10:24, Book v Crew 12:18, ohno v Fun 2:41; Dz v Team 6:08 a double). The test is
  whether a team mate of the capper walked back for the next flag by the cap, not where he stood at the capture; a
  capper's own set-off is never read before his cap; a double run from its start is one run, told when it starts
  (R-854). There is no minimum lead: a second runner truly gone 1 s before the cap counts (R-856; its HC v Team example taken back by R-1199). A second runner who leaves the field and stops short of his spawn on his way home has gone back from when he turned for home (R-960: hold v RACK 3:04, Men v RACK 0:51). A hand-off and a double run are told apart afterwards, by what the players go on to do (R-340); in the
  flag grid a hand-off counts as a single run (R-426).
- A flag returned (R-620, R-622): a flag put down goes back only when an enemy player picks it up, never by itself;
  its cost is the delay of the next cap, the boost it can lose and the player sent back, and what is measured is
  the flag difference that follows a returned hand-off, since the tally already holds the boost and the player
  (R-626). A contested return (a hand-off returned) is told apart from an uncontested one (a flag that lay and was
  returned later). Out of range of the enemy is no enemy player
  within about an aggro bubble of the put-down (R-623). What the hand-off is read for: a frontliner up on flags who
  runs his flag all the way to the stand against one who hands it to a midline player; at the opening, eight
  against seven, a flag kept on the frontliner against one handed on out of range; and who holds a held flag, the
  primary defender or flag runner going by build (R-624). *As built* (`jobs.flag_hands`, a record beside the plays):
  one record a put-down (who and of which line, dead or not, where, the enemy in range, and what became of it: a
  team mate took it up, its carrier took it up again, returned, left lying) and one a flag life. A hand-off is a
  living player putting the flag down with a team mate within an aggro bubble of it (R-630). A returned hand-off
  costs about a third of a flag for a minute and is made up within three: the cost of one run (R-631). Returned in
  the next 15 s (R-629) is back at its spawn within 15 s of the put-down. When a flag went back is gvg.report's own
  flag object at the spawn (R-481; *as built*: `Moments.flag_backs`): a pickup is the next flag only
  when the flag had gone back, and any other pickup takes the same flag up from where it lay, however near the
  spawn; who returned it is the living enemy player nearest where it lay that second. A flag put on the hall's
  other flag stand (the Obelisk flag stand) goes back at once. A flag brought up with the team, put down and taken
  up again later is no run until the carry that takes it up (R-505, `Moments.not_run_first`). Up on flags, for the frontliner's run, is the
  held stand (R-627). Which builds are the primary defender or flag runner is left to the data (R-628). The usual defender is
  the Mes/A, otherwise the midline player who carries the flag most, a Word of Censure smite monk included (R-1068,
  R-1079).
- Flag lead is a tally in which the stand counts as one flag: about half a flag from 0.35, a flag from 0.8, a flag and
  a half from 1.3, two flags from 1.7 (R-408, in his units of R-375). Flag position is never judged from who holds the
  stand (R-045). A lead is something a team keeps or gives up for something else (R-412). The runner's cost is no fixed
  figure; the data shows it (R-423). Ahead on flags is the tally; gaining on flags is apart from it, and read two ways:
  a team further along its run than the other in theirs this second, the other's lead shrinking, though not ahead
  (R-1081); and an advantage built or lost over several runs, read on the trend of each team's holds from one exchange
  to the next, which says nothing before two exchanges (R-1098; hdm v Men 3:53). *Not built.*
- A flag advantage gained is 0.35 or more; going "less negative" counts (R-426). For a lone defender part-running, 0.15
  (R-430).
- The flag grid, their run against ours (R-426):

  | They | We | Our job |
  |---|---|---|
  | single | single | get the flag in, lose no more players than they do, end no worse than half a flag behind |
  | single | double | gain 0.35 or more through their next cap, and lose nobody while two are away |
  | single | stay | kill with the extra player while their runner is away |
  | double | double | as single against single |
  | double | single | kill or take ground with the extra player, and end no worse than a flag behind |
  | double | stay | kill with the two extra players before their flag is in |
  | either | a flag already in hand | answer their cap at once, or cap just before their boost (R-040) |

- Their boost 30 s away: run to deny it, or concede it for kills (R-434, item 2).
- A flag held at home is no flag run (R-576; the reading as built stands, R-869): a carrier who stays on his own ground inside his team while the enemy's
  main team holds them in their base has sent nobody; it is a flag in hand (R-553), with no runner at a boost and
  nothing to answer. *As built* (`_held_carries`): the flag does not leave its own ground in the carry or by a
  hand-off; on more than half its seconds all his team but one at most is on that ground, three or more of it with
  him, and five or more enemies are in his base. A team with players out on the map has a runner, though he is
  stopped at his door (HC v cope 2:53); an unheld team's flag is R-505's. *In the record of decisions (round 10):* a
  flag whose every serious carry is held at home or a part-run (R-535) is no flag run and opens no double run; it is
  stored as `flag carried at home` (ENGINE_NOTES 51).
- What a one-player push is worth (R-588, his suspicion, borne out as far as the matches go): it does not stop a
  flag (their flag gets in as often as with nobody pushing), and the pushing team is better off in flags where it
  sends a runner of its own. Two or more pushing stop it more than half the time. A reading, not advice.
- Pushing the flagger is its own record (R-371). Who pushes (R-573): a player who hits or casts on the flagger; a
  player who travels with those players, such as the monk healing them; not a player who is only nearby because a
  fight with the flagger's helpers is happening there; and when the main team itself moves onto the flagger it is the
  whole team's push. A runner who has just capped and is hit as he leaves the stand is not yet the flagger: he is
  from when he is on his way home for the flag (R-577). A player waiting at his own footmen to be handed the flag is
  not a flagger until he has it, and one enemy on him there is no flag push; before he has the flag a player is the
  flagger only on his way home for a flag at his own spawn (R-1148; xxx v ohno 14:28). A runner waiting at his own base for his flag, with one enemy on him, is a flagger being pushed: he is home for the flag (R-1156; HC v Men 20:00 to 20:37; b, a flagger only once he has it, if a breaks things). *As built:* a carrier whose flag has stood in hand at the stand for 15 s has arrived and is not
  pushed; on him means inside an aggro bubble of him for 6 s, or having left his own main team for him, or from
  range landing more on him than on the rest of his team (the caster at range is the push when nobody is nearer); a
  push begun on him on his own goes on while their main team stands on him on his own ground. It counts from 4 s
  when the flagger reaches his team with the pushers
  still on him (R-418); a main team that walks its fight onto a flag held inside its team is a main team push onto the
  flag (R-401). The pushers' job: the flag stopped, or 30% late against the usual arrival for that hall and side; their
  own flag lead is not in the test (R-427). The flagger's side sends help or flags through it (R-034; R-434, item 8).
  Two flaggers on one another (R-528): the one who lands more on the other is the pusher (the same, the one who was
  on the other first); the flagger pushed is not counted among the players pushing, and a push left with nobody who
  landed anything on the flagger is no push (his marks, Men v hold 3:12 and HC v hdm 8:34, both No decision).
  A push on a flagger or a split (R-530; intent is not read, only what the players did): players who cross for a
  flagger already on his run (going back, at his spawn or carrying), are all on him within 20 s of crossing and leave
  the enemy's ground with him or within 20 s of the push ending are the push on the flagger and no split (Men v RACK
  0:36, 1:32; HC v Team 4:24; HC v cope 3:24). Players who stay on after the flag has gone ("a true split would
  likely stay and try to take NPCs"), or die there, are a split whose defender carries his flag (R-430; HC v cope
  0:20, 0:32, Classic). *As built (round 10, the execution record only; ENGINE_NOTES 44):* such a span is stored
  `split defended`, with no fault on the runner's defence or his team's help. The plays still tell it as a push: that
  half is not built.
- Pushing their flagger is a decision of its own, beside the answer to their run and not one of its answers (R-591):
  it touches more than flags (splits, player advantage). For most games it is part of the main team's fight. It is
  read on his five questions: does it make a flag advantage, more kills, more NPCs, a team more open to a split,
  more deaths of its own. It is not a family (R-597): its readings stay a report.
- A part-run is not a flag run (R-535, R-536): a player back at home for a split who carries his flag some of the
  way on his own ground and puts it down, because he has to be back in his base; he always goes back to it (the
  player who hands the flag on and joins his main team has run it, R-504, R-505), and usually nobody is handed the
  flag: it is taken up by another player more than 5 s later. It is told on the split he defends (the job of
  R-430: a slight flag advantage, no pit NPC lost, not dying), it has no runner, and the enemy has nothing to answer;
  the run begins when a player who is not part-running takes the flag out. As built (`Moments._part_carries`): he
  never leaves his own ground with it; he is counted in a split's defence at some second from 12 s before the pickup
  to the end of the carry; he is without three of his team on half or more of it (a carrier in the middle of his team
  is a runner being stopped); the flag was not in his hand before the gates; nobody pushes him as a flagger meanwhile;
  and for 12 s after he puts it down he is still on his own ground (R-536).
- Shadow of Haste runs are bad examples (R-438, which corrects the premise of R-393): the mechanic was removed on 22
  October 2026. Before that date they stay in the flag lead (the state of those games) and are left out of everything
  that teaches or scores the flag decision, with the other team's answers to them; from that date a bar carrying the
  skill is an ordinary runner (R-456). *As built:* a flag play is set aside when either run in it is such a run.
- A flag run's moment (R-461): a runner setting off from inside the greater stand area goes to run when he leaves that
  area (Corrupted, Meditation, Weeping Stone, Nomad's, Frozen) or the flag stand area itself (Druid's, Jade, Solitude,
  Imperial, Warrior's, Dead, Wurms, Burning, Uncharted: R-463); from anywhere else, when he sets off. *As built, from his
  marks on TFS v 옷옷옷옷 (drafts):* a flag picked up by a player already at home, or by a team held in its base, and kept
  there over 20 s starts its run when its runner takes it out; a flag is in hand only in the stand or the greater
  stand area; the answer to a run is the flag already on its way if it goes on to be capped, else the run set off for;
  a double run needs the second runner to take the next flag within 30 s of the cap; a flag put down for good ends its
  run there, and at a hall's second flag stand (the Obelisk flag stand on Meditation, his answer) that is a cap of it.
- The opening is told as one description (R-520): where each team's players went from the gates (to the stand, out on
  a split and by which door, back at home, or waiting at the flag spawn for the next flag), who brought the first flag
  up and what became of it, and who capped first and who capped over it, with the times. *As built* (`jobs.opening`):
  read when the main teams first stand within 2,500 of one another, between 0:20 and 0:46. The first run decision is
  the row after it.
- On the page every flag run is told once (R-521): a row is a run and the run that answers it; a stay that follows is
  said in the same row; the two legs of a double run are one run.
- The opening is read (R-479): each team's first flag is a run, and a player left at the spawn for the next flag is
  part of the call. While nobody has a flag capped nobody is behind on flags: a first run, single against single,
  carries only "get the first flag in" (R-500). A team that runs no first flag carries no stay job there, only
  the first flag (R-565): the flag walks up with the team that brings it, so no player is away for it.
- A flag a team mate takes up seconds after its runner put it down is the same run going on, not a new one (R-580).
  *As built* (`Moments.handed_on`): within 3 s, or however long it takes while the team mate who takes it stands by
  it (an aggro bubble from it or less) from the second it was put down. Any other flag taken up again, by a team mate
  who comes to it or by its own carrier, is a run from where it is taken up.
- A player sent for a flag left on the field is a flag decision (R-581). A first flag left lying for more than
  2 minutes has been left (R-586): lying for less it is still the opening's flag; lying for more, or held before the
  gates and carried by nobody for as long, the opening says what was brought up and put down, or that no flag was,
  and the take-up is a run of its own ("sent for the flag left lying since ..."). A later flag left lying is a run
  from where it is taken up. Either run starts when its taker sets off for the flag, going for good (R-706, R-548):
  *as built*, when a team mate came for a flag another put down, from when he left his main group and drew nearer it
  (a carrier taking up his own flag again is no one sent for it, R-581, and starts at the take-up).
- The opening names every player who carried the first flag in the match, in the order they first carried it
  (R-587: "brought up by Mes/A, handed to 8 Monk").
- What a team reads at the opening (R-590), in his order: how many players the other team has at its main team
  (eight against seven with a player back: send one back too, or hold the flag and let them cap first; seven
  against seven: cap first, or fight the 7v7), whether they have a split out, whether they have no flag, and on whom
  their flag came up and when they hand it on (a frontliner with a player back means to cap first; a stand mesmer
  with eight means to hold; a flag on the usual split response invites a split). Capping first is a disadvantage
  (F25). *As built:* each opening play carries what the other team showed, the line of the first carrier
  (`common.line`), the record 5 and 8 minutes from the gates (R-599), when each team's next runner turned for home,
  who ran its flags, the first death of the match and how far each main team stands from the flag stand 10, 20 and
  30 s after the teams meet.
- A team holds its flag for one of two reasons (R-600): it is already in control of the stand, or it wants the 8v8
  without the flag game. In control of the stand is having the flag stand captured (R-604): there is no concept of
  control by standing nearer it. A team that has capped and holds its next flag has a flag in hand (R-553), which is
  not the opening's first flag. *As built:* a hold is a first flag in hand at the stand 15 s or more before it is
  capped; where both teams hold, the two make the same call and nothing is read from it.
- The opening's decisions are seven (R-611): who goes where from the gates; whether to bring the first flag up and
  on whom; at the stand, cap or hold; hand the flag to another player; send a player back for the next flag before
  anyone has capped; split, or answer a split, in the first 3:00; and what to do with a flag when they bring none.
  Who caps first, and whether anybody caps, is what the two teams' choices come to and is never a call (R-608).
- The first-minute errands (R-878, R-924 amended by R-936): on Druid's Isle the vine seed is one decision of the
  opening with four answers for each team, its seed kept home, put on its own circle, put on theirs, or capped later
  (R-928); its costs are figures beside the price, the enemy's entries over a team's own vine and the carrier's time
  away from the stand (R-929); a vine stays up for the match, either team may steal either seed, a dropped seed is no
  weapon (R-930). The cap of Isle of Meditation's top obelisk in the first minute is a decision of the opening, like
  the vine seed: each team caps it in the first minute or not, told with its costs, a reading and not advice until
  its held-out test shows a gain (R-992, amending R-936 and R-937; capped in 79 of 153 matches, 67 of 120 caps in the
  first minute, the statues' Fireballs only on the team without it); a cap after the first minute is one line, team,
  runner and time, with no price or verdict (R-937); the engine's caps there are caps, read 2 to 3 s early (R-970); a
  cap there is a put-down followed by a flag at a spawn with no pickup between, a flag only dropped there is no cap
  (R-931). *Not built yet* (round 2, step 9, on `docs/opus/spec-3.8-vine-obelisk.md` once checked against the data).
- A cap of the stand the replay records with no player (141 of 8,787; mostly both runners arriving together in the
  opening) is given to the one team with a flag carrier at the stand, else to the team that takes the boost 120 s
  on or holds the stand at the next named cap; one that still has no team stops the run (R-969). *Not built:* with
  round 2's Phase B.
- Druid's vine seed is not an input of the win model for now (R-971).
- What a call at the opening is judged on (R-596): flag advantage and kills first; then, to a smaller extent, the
  boosts and the chance of winning at 5:00 and 8:00; and the NPCs lost to a split. That teams do different things
  on what they see shows a decision is made; whether it is the right one is read from the data, each call from the
  side of the team that makes it. *As built:* set level on strength alone (an opening has no minute before it);
  like spots and the test on unseen matches only where teams divide; a call nearly every team makes is under the
  floor and is shown as it fell.
- The usual split response (R-593, R-598): the player other than a monk most often sent from the main team to a
  split, the runner left out; usually a Mes/A, a Necro or an Ele. *As built* (`cases.usual_responder`): a guild's,
  over every stored match: who it sends first, one or two defenders, the players who ran that team's flags in the
  match and the monks left out; five or more splits and 35% of those counted. (With the monks counted it is the
  8 Monk for nearly every guild.)
- A flag handed on is one runner: a half run is a single run (R-504). A double run needs a second player who has
  gone back for the next flag by the time the first caps (R-472, R-485, R-854).
- A run is the answer to theirs when its runner turned for home before their flag went in, though the run's own
  moment falls just after their cap (R-498). A stay ends when their flag is in (R-501).
- A flag run is judged from the decision to run to its cap: what the team does after the cap is another decision, and
  its cost is not the run's (R-471). A run is not blamed for a deficit already there: the flag test is no worse than
  half a flag behind at the end, or no further behind than at the start (R-474).
- *As built from his marks on round 3 (checks in the review key, not rulings):* a result counts only the players of
  the situation (the deaths that made the numbers are its cause, not its result); a numbers difference is told once (a
  level spell or a reversal shorter than a numbers moment is no break in it); a player is in one fight at a time (a
  split player, or a defender, standing with three or more of the attackers' other players is at the main fight);
  pit archers are the archers his hall labels place in the pit, each told by his own number in the hall (R-1226), and on
  Isle of Solitude the archer by the bridge; a coming boost is timed from the stand's capture,
  never from another trigger of the same moment; a double run is the pair of runs, the second flag included.
- A held-in team's own flag run is told as a fact (who, by which door, capped or not), with no job and no verdict (R-621); a run that leaves the
  base once the hold is over is an ordinary flag play, judged from the hold's end (ENGINE_NOTES 79).
- Held in its base (pinned): a break-out meets the job only if no player and no pit NPC was lost before it (R-478).
  It is no decision family: "the only thing they can do is to try to kill and keep up NPCs"; what a team already
  losing does there that gains or loses win points is read as execution, with the execution measurements (R-619,
  R-621; not built). What the held team heals, its NPCs or its players, mostly follows what the holders hit: it is
  a reaction, never a call or a fix, and a hold is told with what the holders went for, NPCs or players (R-658; not
  built).
  *As built:* held in is the main team on its own ground no further out than its doors with the enemy's main team on
  that ground; a break-out is half the living players, four at least, out past the doors where being held in ends.
  A held team has no flag decision (R-621); the other team's flag run is still told, once, from the side that runs (ENGINE_NOTES 78).
- Which games count: from 6 September 2026 (R-864), and never a game in which a team fields a henchman (R-476, R-477); a team
  of seven with no henchman counts. Nor the five matches whose clock cannot be trusted (R-989: the recorded length far
  short of the Lord's death, the base res drifting; `data/model/clock_games.json`). A draft number moves only on a fresh game's evidence and a GvG reason (R-480).
- A flag run's job counts only deaths at the main fight: deaths out on a split, and deaths defending an enemy
  split, are the split's own (R-466, R-443, R-499).
  Staying against a run is also met when their flag does not get in (R-468). The flag decision is told once, from the
  side that ran second (his mark, hdm v hook 7:07). A flag never carried out of its own base and pit is not a run.
- A numbers difference is a moment only where that fight is being fought (*draft:* its players start more than 0.7
  casts or attacks each in 10 s), and the kill is asked of the side up on numbers only where its damage can kill
  against the monks there (R-457; his marks, hdm v hook 4:12, 6:52).

## Splits
- A solo split is one player through the back or an unusual route at the enemy's pit or NPCs; three or four go for the
  NPCs by the back door; four is a 4-4 (R-110). A split from 0:00 is a split (R-357). A main team pushing into a base
  held by a passive defence is a main team push, not a split (R-364), where that group is the group with the flag job or the whole team (R-1093). An even split fight is one record while the same
  two groups stay engaged, wherever it drifts (R-365). An attempt ends when its players are back with their main team,
  dead, or 20 s on their own side of the stand (R-363), and when three or more of the rest of their team are standing
  with them on the enemy's ground: it is then a main team push (his marks on Men v Apes). It is so by whichever door
  the rest come: in behind it (HC v Team 13:16) or by the other door, a pincer (Men v hold 10:58) (R-560); the rest standing at the other door without coming to the fight have not merged (R-1093, R-1094). Players
  who stay at the enemy's door while the larger part of their team forms elsewhere are a split (R-561; Men v hold
  19:38, Men v Apes 7:10). *As built:* the rest of the
  team is who is not on the split at that second (R-439): a player who went home from it is of the rest (Men v hold
  11:10, "warrior is just jointing the mainteam fight that is now in pit"). A split ends when its
  players leave it, die or are reached by the rest of their team, never because the main team's name has moved to them
  (R-1134; round 11, ENGINE_NOTES 13; hdm v Men 16:22 runs to 24:58, https://tolkano.com/match/1792268622438647), and the
  record of decisions closes on the same second as the play.
- When a split starts, is told and arrives are three seconds (round 10; ENGINE_NOTES 14). It starts when its players
  part from the main team, at home too (R-1172, R-1174); it is told when the enemy would see
  it (R-510, R-562), and no play's time moves with the start; it arrives when its players first stand on the
  defenders' doors, footmen, pit or base (R-440) for good. "Never stood there" is an outcome. The arrival is stored and
  read by no play (R-496).
- Players who part from the rest at the back of their own base are a split from the parting (R-1174, R-1223: NwAy v Men 10:43;
  R-1209 withdrawn). As built the split told at 13:00 starts 11:55. A chase, and players getting out of a lost fight, are no
  split; a split ends when it is in casting range of its main team (R-1223).
- A lone player is splitting only when he hits NPCs or trades damage with a defender (R-381). *As built:* asked of the
  record of a player who was alone throughout, and of any stretch in which a player is left on the enemy's ground by
  the others of his split (Men v hold 9:56, "he is not splitting"); a lone player on his way in is a split from the
  crossing. The record of decisions stores him as `lone player out`, with no answer to a split (ENGINE_NOTES 51).
- A team in two groups is two teams until they properly merge: each group is its own fight, counted on its own,
  whatever it is called, since the defending team can turn on either and kill it before the other group's monks are
  in range; by whichever doors they stand at (R-1093; Crew v hook 4:40 to 7:10; Men v NwAy from about 3:50, the four
  at the back door while the main team falls out the front, R-1188). Two doors, or two bases, are two splits;
  strung out at one door, or on the way in by one lane, is one split, though its players are out of casting range of
  each other; a player is on a split from when he arrives (R-1124, confirming R-1093, R-421 and set 4 card 7). For measurement, size decides an uneven
  divide (the larger group is the main team, the runner counted with the part he returns to) and the flag job
  (R-335) decides only an even one (R-1108, amending R-1093), save where the part left at home is held in (R-1112),
  a split grows past the rest (R-1113), or the larger part goes round the back into the other team's base while the
  smaller part stays on the flag: the part round the back is the split, whatever its size (R-1123; hdm v hook 0:08 to
  2:20, ohno v NwAy 1:10 to 1:42); in his own speech, and in the report's final form, the
  flag side is the main team. The other group is the split, whichever walked away. *As built* (round 11, ENGINE_NOTES 60): the missed group is told as a split play of its own beside the plays already told, held 12 s; an even divide is told with no main team named. A split is a split while it
  hits nothing (making space). Properly merged: from the second a monk of either group is in casting range of one of
  the other group's players, held 12 s (R-1094); this is R-560's "comes to the same fight". *As built,* read for the numbers
  only (R-1249, ENGINE_NOTES 85); a told split does not end by it (counted 19 December, not built: it loses four Classic rows). *Not built yet:* the
  engine names the split by who left the largest group; round 6, items 1 and 2.
- Not a split: the last one or two of a main team that wiped, left behind (R-442; R-439). But two players who stay on the
  enemy's side after their push is driven out are a split (R-1163: ohno v One 11:26 to 13:16, its Ranger and Ritualist in One's pit and by
  its back door; told from 11:54 as built, PLAN 8 round 12, item f). A group that went out to answer a
  split and follows it home stays the answer while the group it chases is in front of it, until that group is dead or
  back with its team; if it then stays on their ground and hits their NPCs or base, it is a split from that second
  (R-1092, refining review key s1-20, s1-26; Crew v hook 3:00 to 5:08, the game of 19 September). Still so once the
  chased players are home or dead, for as long as those after them hit no NPC (R-1235; the same game, 3:46 to 4:18). "Named by what it is
  doing" decides answer against split only (R-1093).
- A split's answer is who is fighting it, or giving ground in front of it while it follows them; a defender who walks
  off to another fight has left; enemy players near it but not turned to it are in reach, its danger and not its
  answer (R-1093, R-1092; Crew v hook 5:06 to 6:40: three against four). *Not built yet:* the answer is counted by
  who stands within 1,250; round 6, items 1 and 2. The space of a split (how far each enemy player not in its fight
  is, in walked seconds; its own seconds to safety) is stored in round 6, item 2b, and judged by nothing.
- Two groups each going to the other's base at once are both splits, a base trade, and neither is the answer; each
  team's defence is whoever it left at home (R-1091; NwAy v hook 0:04). *Not built yet:* round 6, item 2.
- It counts from when it can do something: at the enemy's footmen, base or pit, or met by a defender (R-440). Its decision
  moment is when it is committed (R-562): for most the crossing to the enemy's side (R-458).
- It is told once while it is defended and nobody collapses on it, with each change of its numbers beside it, and cut
  only where the kind of answer changes: nobody defending, defended, a collapse, the whole team (R-469, R-365; this
  amends the phase by phase reading of R-439 to R-449). *As built:* headed by the numbers it had for longest before
  anyone in it died.
- The attacker's job is set by the answer it meets (R-428):

  | The answer | The split's job |
  |---|---|
  | undefended | take NPCs |
  | 1 v 1, the defender not a monk | kill or take NPCs |
  | 1 v 1, defended by a monk | hold him there; the main team's job is to kill (R-114) |
  | a player or more up | kill or take NPCs |
  | even | take NPCs or kills (the split made the move, so it should seek the advantage) |
  | a player or more down | hold more defenders there than its own number and lose nobody; what the team made of the extra player is beside it (R-517) |
  | collapsed on, or a full collapse | survive it and lose nobody; what the team gained elsewhere meanwhile is beside it (R-523) |

- The defender's job (R-428): one defender, or a player down: delay and stay alive. A mirror: hold it even. One more
  than the split: kill it or drive it out. A lone defender is credited with the 1 v 1 defence whether or not his
  part-run is met (R-447); the part-run's own job is a slight flag advantage, no NPC lost, not dying (R-430, R-023).
- NPCs (R-443): the defence has to protect the pit NPCs only; for the split, footmen and outer archers count as NPCs
  taken. A split is credited only with what its own players did: a death or an NPC elsewhere on the map is not its.
- Damage against monks, from good play (R-457, with R-444, R-114 and R-120): two or more damage can kill against one
  monk, four or more against two, five or more against three; three are not expected to kill two. The job to kill at
  the main fight comes from the same ratios there, not from the monks the split brought, and goes only to a side that
  meets its ratio while the other does not; a side facing no monk there always has it (R-462, ohno v Fun 11:10), but a side with no damage in a group never
  holds the job there (R-1073). A weapon character carrying the flag, an axe or dagger Assassin included, is out of
  his team's damage for the seconds he carries, and a play's job is read over the play (R-1064, R-1072, R-1077); for defence he still counts as a body, so a side's player difference for its own kill is its attackers less their bodies (R-1086, his working view to be tested). His
  description of how the ratio and the flag game work (R-1082: two on one kills when the monk is low or his side is
  outnumbered; both sides can hold a kill at once; flags and splits are played for a player advantage) sets the
  levels, counted in halves (R-1083): a kill is expected at two or more damage more than their monks; a chance at 1.5
  more, or one more against a lone monk whose side is outnumbered there or who is low on energy; not expected
  otherwise; both sides at 1.5 read "a chance for both". These names are read from the edge, not the level (R-1090, amending R-1083 and R-1089): the engine stores the measured rate on the fight's terms (R-1089), and a kill is expected of a side only where on those terms it kills clearly more than it loses; terms where both sides kill alike read "even: kills both ways", however many kills there are (five damage on three monks at eight on eight: 0.55 a minute each way, edge nought); the level stays stored beside it, and his examples are shown beside the rates. *Not built:* the next round (R-1084). A weapon character
  carrying in where a hand-off or a drop was open is a decision of its own, with no execution fault for the kill not
  made while he carries (R-1085). Keeping eight (R-1095, widening R-1087): a team that does not run when the other has capped, or does not cap first, gives up flag advantage and risks the boost to keep eight in the fight, usual in builds that need all eight to kill; the team ahead that stays (R-1087: not one clean moment, it may come twice) makes the same choice; where both keep eight there is no decision and the play is the fight. A wait after a cap is never free: a team not running gives up potential flag advantage from the second it stops until it has a full back-up (its flag capped and a flag in hand, or safe on the ground, right next to the stand), measured on R-408's tally as the tally it would hold had it kept running less the tally it holds (R-1099). Zugzwang needs both teams to have a flag to cap with: a flag at the stand against a flag still at home is not zugzwang and the team at the stand should cap (One v ohno 0:52, confirmed on the corrected facts, R-1096). A flag carried before the doors open and left in its own base is a flag at home, for whether a team can run and for keeping eight (R-1097). A flag run and a double run pay, beyond the runner's seconds and the fight's terms without him, two things: the carrier is not there to split or to defend a split, and he has no weapon sets while he carries (more interrupts, less output, more death risk); a double run pays the same and buys the tally and their runner drawn out (R-1100). Flags are also run to avoid deaths, not only to make a kill (a team strong eight on eight, or playing for 28), so every decision carries kills made and deaths taken apart (R-1101, adding to R-1082). Flags and splits are different decisions: a team that runs can also split, and a team that has split still chooses at its cap whether to run; a turtle is a full collapse that never leaves the base, not a choice of its own (R-1102). *Not built:* round 6, items 4 and 5. A state held 10 s is too short to be a moment; the length is
  measured from his commentaries (R-1080).
- Timing: an answer within about 15 s is on time; 60 s is late (R-116). After kills at their base, the NPC job needs
  the time to reach the pit before their base res; otherwise the job is to be out, or set for the fight, when they res
  (R-445, R-147). *As built:* 20 s more than the walk (`AFTER_WIPE_MIN_S`, draft).
- At a base res (R-507): a team that left the base before the res has left, though it stands in front of the door
  again as the res lands; a team on its way out as the res lands has not stayed; a player left at a door on his own
  has not stayed. A team standing at a door together is in the base. On Isle of Jade a team at the footmen is not in
  the base: "too far to have an issue with base res" (R-574); nor on Warrior's Isle, Weeping Stone, Meditation, Wurms
  or Solitude (R-578).
- What a base res threatens (R-589): dying to it, for a team already heavily favoured: staying in range, low on
  health and energy with NPCs on its players, while the enemy resses at nearly full strength. *As built:* a stay
  carries the health of the players in the base as the res lands, how many stand right inside (the pit or the base,
  not a door) and the pit NPCs alive; energy is not in the replay.
- The base res as a decision (R-592, R-609, R-610, R-614): only in the danger spot. It is the main team's (a res onto
  a split is another thing, R-595), and in it teams are not pushed out. The danger spot is his three factors
  together: half of the team past their res shrine, two or more NPCs attacking them, and heavy damage taken in the
  minute before, which is 300 damage a player, hits and degen (R-676; 250 on hits alone before it, R-615); low health is not one ("they are already
  likely to die", R-602). *As built* (one reading, `jobs._res_stand`): three or more of the main team in their base
  20 s before the res, half or more of those past the shrine by the walk, two or more enemy NPCs hitting them in the
  20 s before, 300 or more damage a player in the minute before (hits and degen). A base res in the danger spot is told with its call
  (stayed through the res, or left before it); every other base res is told as context with no call, saying which
  part of the danger spot is missing (R-614). Men v BcS 6:00 and DUM v ohno 8:00 are outside it and stay out: "they
  look distinct (low NPCs in particular)" (R-618).
- The factors of the call in the danger spot (R-613, R-616): the morale difference and whether the stand is capped.
  Significantly lower morale is 30 or more under theirs over the eight (R-616). The 12 minute breakpoint (R-603) is
  recorded and not counted. The chance of winning is not a factor ("we don't know what win chance we have"), nor is
  health ("it correlates with death regardless of the situation"). *As built* (`jobs.res_factors`, `res.factors` on
  the play and said on its row): against the stay are morale 30 or more under theirs and the stand not held;
  `against` counts the two, `late` is kept beside them.
- Staying in the danger spot is a gamble (R-601): falling out takes away the damage, the NPCs and the range of the
  players who base; staying risks deaths for the NPCs and kills of the seconds before the res. Whether a stay there
  is a mistake is not known, and his assumption is that staying is usually correct (R-617): the engine gives no
  verdict. It says, for each danger zone base res, the chance of winning the team had, what stood against the stay,
  the deaths it took and the points it lost or gained (*as built:* `cases.res_sentence`, section I of `cases.py
  res`). What a death costs there is priced (`cases.py res`, F). A team gone a middle 12 s before the res has fallen
  out (R-605).
- Taken out: the race back when a split ends (R-448; it was item 6 of R-434).

## Collapse
- **What a collapse is (R-1222, 15 December; it stands over the lines below).** An attempt to kill the split or push it out; a defender is
  trying to save the NPCs, and even is enough for him. Usually more players than the split has; often, not always, by the
  collapse route; often added to a defender already there, or overwhelming force when nobody defends. Who turned first is not
  part of it: that was Claude's, is still in the engine, and goes with the build (PLAN 8). **A join (R-1224):** they come to hold the pit
  and defend with someone already there, and make no attempt to kill or catch the split, even if they are briefly more than it.
  **What tells them apart, in general (R-1225):** a collapse gives something up, usually a player advantage at the main team, to send one more than the
  split has and try to kill it, often by a path between the split and where it would fall out; a join gives nothing up, only matches the split, often by
  the safe way (the base, the front door and pit). Cutting it off is a sign, not a condition (NwAy v Men 11:48, a collapse to him, either answer passes, R-1229). A Prot who follows and makes it even does not undo it.
- A collapse is its own call, apart from defending: players leave the main fight to kill the split and go back, at the
  cost of flags (R-429). The defence must become at least one more than the split; a join that makes it even is a join
  (R-441). A player who comes and stays is "add one"; come and go is a collapse (R-429). *As built:* a visit of 45 s or
  less (`COLLAPSE_VISIT_S`, draft), counted on the whole defence, those already there with those who come (round 11,
  ENGINE_NOTES 61); those who come for a flag, from the base res or were home already join, whatever the numbers; a
  collapse and a join in one change are two rows (R-514).
- A full collapse is the whole team turning on the split. The split's job: survive and gain elsewhere. The defence's
  job: kill it or drive it out, at the cost of flags (R-428, R-429, amending R-111). It counts from the turn, a few seconds on, when a player in the game could tell the team is
  going to collapse, whether or not it reaches the split (R-508). *As built:* five or more making for the split
  (400 nearer in 4 s to where it stood), or all the team but one on it or making for it, for 4 s; told 4 s after the
  turn began; 12 s of making for it when the team does not reach it; the team arriving is the same collapse. A whole
  team found on a split with no turn read before it is still a full collapse (six or more on it). The went-home clause (five or more of the defending team gone home at some time after) does not make a
  full collapse (R-1114; hold v RACK 7:00 to 7:46 is a split of two with nobody defending it); it is out (with
  `GVG_MAIN_BUILD`, on by default).
- A collapse that kills within seconds is a collapse (his words on NwAy v ohno 5:24 and QenK v Fun 6:37: "both
  mainteam collapses and should be read as such"). *As built:* the seconds at the end of a split that had not been
  outnumbered, in which players come to it from their main team's fight and kill it, are told as a collapse however
  short; who hit him in the 6 s before he died counts on him (R-519), unless the one-fight reading gives him to the
  main fight. A death after a team has turned on a split belongs to that collapse alone, not also to the row beside it.
- Not collapsed on: a player left behind after a wipe, or one walking back and forth through a teleporter (R-442);
  a split killed by players who resurrected onto it at their base (Team v BcS 18:11: "not a collapse, the split just
  had a bunch of people base res on him and he died").
- hdm v 옷옷옷옷 4:06 (review key s1-26): one player coming from the main fight for 16 s, with one already defending,
  against a split of two, is a join that makes it even, not a collapse; R-441 stands over his earlier approval. *Open:*
  the engine reads one defender there: two more are within reach for 10 s each, under the 12 s.
- Whether to collapse has no fixed line (R-122); a quick collapse that does not kill fails twice (R-123). Not built:
  the snare on the defender (R-121) and the shadow with a snare (R-125; R-434, item 9).
- A collapse route is the other way, between the middle and a base, taken to catch a split during a collapse or to
  add a player to a split; it works both ways (a split goes back to its main team by it). It is not the defenders' way
  home (R-1195). Halls with one: Meditation, Solitude, Uncharted, Weeping Stone, Nomad's, Imperial (there "over the
  bridge", R-388), Wurms, Frozen (R-1196). "Through mid" is along it there (R-385, R-388, R-1178); on halls without one
  (Corrupted, Druid's, Isle of the Dead, Isle of Jade, and the rest) it stays the flag stand and the greater stand area
  (R-385). *As built* (round 11, ENGINE_NOTES 62): each
  player's way in and back on a split, and each collapser's way, are stored and read by no play (R-496).
- The halls' ways (R-1196): front door against back door matters on Corrupted, Meditation, Solitude, Druid's,
  Uncharted, Jade, Weeping Stone, Nomad's, Imperial, Warrior's, Wurms, Frozen and Burning (not on Isle of the Dead,
  R-1198). A flag run's front or back door is read but need not be told as a rule; on Imperial Isle the door a
  runner leaves his base by is not told. The flag-run choices besides the door: Druid's (the vine seed or the front
  door), Jade (the portal, R-312's coral way, or the bridge; R-1198), Imperial (the short way or the long way). *As built* (round 11,
  ENGINE_NOTES 62): stored on each run and split, read by no play; the door a play tells is still the old field (PLAN 8 round 12, item c).

## The Lord push
- One Lord play only: the final one, the play for 28:00 (R-1184, with R-640; it replaces R-641's two kinds and R-646's
  three signs, R-1187). Late in the match each team decides whom it sends to the enemy's base (for the kill, or for
  the most Lord damage) and whom it keeps to defend (to protect its Lord and hold Lord damage down), by the Lord
  damage it already has, its DP and the pit NPCs alive in each pit; where the other team makes its own play in answer,
  the two are one play, told once (R-640). It happens at most once a game, has no clock (sometimes at 24:00, sometimes
  at 26:00, sometimes earlier; very rarely after a base res) and is told by its shape alone (R-1184; R-653's 25:00
  line is gone). A game has one only where it is still open late and a team sends players to stay in the other base, for Lord
  damage or the kill; a late kill by a team already winning is none, and most games end before one (R-1212). It needs more than one player out: a team's send counts only at two or more, and one player in the other base is the play he is in (R-1239: Dz v Crew yes; Book v Crew, Book v hook, hdm v 옷옷옷옷 no). Its timing is
  loose: what matters is how it ends up (who pushes and who defends on each team, the pit NPCs up, death penalty, the Lord damage
  lead, the focus on Lord damage against trying to kill, the end). Keeping all eight home to kill the pushers is a choice inside it, not another kind, and the send and
  keep choices can change inside the one play (Team v hook from about 24:00: hook sends eight and Team keeps eight,
  then after the wipe Team sends eight and hook keeps eight; R-1187). His three November examples are this play: Crew
  v cope and Team v hook from about 24:00, hold v RACK 24:48 (R-1187, replacing R-641's sorting of them and R-650's
  Lord lines). There is no push on the Lord before it: R-1187 withdraws R-1179.
- Everything else on a Lord is the result of an ordinary play (R-1185, restating R-652 and R-656): a team on a Lord
  before the final play, at any clock, is told as the play its players are in (the split, the push into the base, the
  numbers advantage, the wipe), which keeps its name. That play's record carries the Lord damage gained while it ran,
  credited to the play whose players hit the Lord, and the kill as its result (chic v DUM 17:40: chic's split gets the
  credit, and a team that stays for a flag while its Lord dies made the wrong call). No third kind. "Hit the Lord or
  hit players" inside a fight in a base is not measured as a call: its Lord damage and any kill are that play's
  result, and no choice is read (R-1186). Lord damage outside the final play is expected (R-1212): this credit is bookkeeping.
  *Built:* round 12, PLAN 8 item 7 (`lordfacts.on_plays`: `lord_got` on every play; landed 18 December).
- Coming off a Lord (R-1181), inside the final play: a team comes off to limit pressure, backing off to let its
  monks' energy recover when the pit NPCs still up make it take a lot of damage; sometimes to try to kill the defenders instead. Not because of
  the defenders' base res: its clock is stored and explains no stop. Each stop stores the pit NPCs alive, the lower
  monk's energy band coming off and going back on, the damage taken just before, a kill attempt begun on a defender
  (never told from where the hits land), and a pushing player's death.
- "28" is the end of the match, not the clock at 28:00 (R-642): a replay may run to 28:14, and a play for 28:00
  may end in a Lord kill before it, so neither the length of the match nor how it ended tells the play. It is set
  when the match allows, often before the 26:00 base res; about 24:30 is his estimate of the earliest, not a line.
  What he saw in HC v Men 22:37 (R-1180): the players stop trying to kill the enemy and go for Lord damage and the NPCs. Where hits
  land is never the start of the Lord push; it gives one stored figure, the focus on Lord damage against trying to kill (R-1212).
- As built (2026-11-23; replaced in round 12 by R-1184 to R-1187): the end of the match is read from where the players
  stand, never from hits on a Lord. The play for 28:00 is one row a match, both teams in it (R-640, R-651). A push on
  the Lord before it, told by the 25:00 line (R-653, `common.PLAY28_FROM`), is a Lord line on the row of the situation
  it grew out of: the held team's row, the killers' split, or the fight they won before they walked in (R-644, R-650);
  R-650's three rows (hold v RACK 24:48, Crew v cope 24:44, Team v hook 24:02) carry such lines and become the final
  play. An earlier visit to a Lord is not told as a Lord row (R-652), and a Lord kill before 21:00 is told nowhere as
  a Lord row (R-656). The result is the match: the Lord killed first, or more aggressiveness at the end (R-142,
  R-632).
- Sent: a player whose place while the play is on is in the enemy's base (R-446), read while the play is on and
  not at its last second (R-654: a player who left less than 12 s before the end counts where he stood, R-579),
  or who died on his way into it (his mark on hold v Dz 26:15, Classic: "hold sends 3 but they die before reaching
  base"); a living player who stops at their footmen or their door has not been sent (R-646, Crew v cope).
- The attackers are the players in the enemy's base, not only those beside the Lord (R-446). They are counted against
  the pit NPCs alive: as many, more, or fewer. The pit NPCs are the Bodyguard, two knights and two archers, and on
  Isle of Solitude the archer by the bridge in each base (R-435, R-140): a defence that loses him has lost a pit NPC, but
  taking him does not turn a push into a split (R-1226, R-1217). Taking pit NPCs earlier means fewer players
  are needed at the end to break Entourage (R-148).
- What is read beside it: one monk or two with the push (R-146); what a send plays for: killing the defenders,
  the kill, or Lord damage, from where its hits land and whether it kills (his marks on Crew v cope 24:44, ohno v
  Book 25:04 and Team v hook 24:02; the kill is read from the result); Lord damage, as a value, not per player
  (R-435, R-141).
- Lord damage is gvg.report's to say, everywhere (R-632): what decides 28:00 is aggressiveness, and raw damage
  matters only for the kill. Aggressiveness (R-634): each point of damage to the enemy Lord, 30 for each attack on
  him missed through Blind (it is Blind or Blurred Vision on a Lord's attacker that matters, not Blind on a Lord:
  R-917), less 50 for each enchantment or weapon spell a team casts on its own Lord, or 300 while
  he has Entourage up; life steal, and what the month's flux does to a Lord, are no team's Lord damage. At the
  rebuild the price of a position reads gvg.report's Lord health for the kill and the aggressiveness lead for 28:00
  (R-635). *As built* on `bundle-4` (`Moments.lord_record`): every Lord damage figure is gvg.report's, each position
  carries both teams' aggressiveness and each Lord's health as gvg.report estimates it, and the price of a position
  reads both. Who is on a Lord and when stays read from the replay's own hits (R-655).
- Once degen is in the engine (R-638) every damage figure accounts for it, NPC damage first (R-649; not built).
  It is the amounts that take it in; who is in which fight stays read from hits and casts (R-655). Degen on
  players is gvg.report's (R-638), and so is degen on NPCs and on a Lord: its summary credits it to the player, the
  condition, the skill and the target, as match totals (R-661, in place of the estimate of R-657). The engine
  reads gvg.report's energy estimate, each player's least and most energy every two seconds (R-664; not built).
- Energy (his thoughts of 2026-11-24, to be worked through with him before anything is built): the monks' matters
  most, the midline's is read too, the frontline's is not (R-665). It is for three things (R-666): monk casting
  efficiency, an execution measure by character that needs no energy record (healing and prevention for the energy
  spent, against overhealing and prots on targets that did not need them); an excuse for execution, by character
  (monks out of energy cannot save the target however good they are; a midline out of energy may be why a team
  does not kill); and an input to decisions with an aggressive and a safe option, as the collective energy of the
  monks in that fight, a team's own and the enemy's. A monk has 40 energy on a staff, 42 on a 40/40 set, 62 in
  single high and 72 in double high, and is read as always having 72 available; single high takes 1 off his
  regeneration and double high 2; his first guess for low is about 15 left in single high (R-667).
- Lord push rows are marked on the page, never in the chat (R-633).
- The defence's job is always the same: do not die, keep the Lord alive, and keep Lord damage down (R-435).
- The engine's confidence that a situation is a decision is one band (R-492, R-515): low when a quarter's move of one
  setting makes the engine stop reading it; medium when it is still read there but its details move, or it goes at
  half or double; high otherwise. Fitted to his grades of five games (top of `tools/golden/confidence.py`).

## Similar cases and the better call (the flag family so far)
- Two cases are similar when they are in the same scenario (their single or double run, who holds the stand, a flag
  already in hand) and near one another on the flag lead, the time to the next boost, the players at the main fight
  on each side, each side's morale, the strength gap and the length of the hall's flag run (R-538, R-432, R-436).
- A build is a fixed state, never a call and never a fix, but it bears on which call is right in every family: what
  the builds can do is matched on as properties, never as labels (R-539, amending "builds stay out" in R-538; R-374).
  For the answer to their run: each team's snares, who their runner is, and with them the res clock and where each
  main team stands (R-540).
- The answer to their run is read at fixed seconds after their runner set off, 15 and 30 s, with their run still
  under way and nobody of ours sent by the read before: a runner sent by now, a double run started, or none yet;
  what followed is read 60, 90 and 180 s on (R-543, R-544); a card's verdict stays as written, at 180 s (R-886), only until
  the kind's own measured time is shown to him (R-943, below, amending R-886 and R-887; the check R-890 asked for). It is never read to the end of their run: a "stay" so
  read takes in every run of theirs that came to nothing (R-542). The opening is a different decision (R-541).
- One clock (R-546): the reads, the windows and the position matched on are all counted from their runner's
  set-off, the second he turned for home (R-498). The page tells a run by the hall's rule (R-461), which can be
  later; that is the play's own time, not the decision's clock.
- A team whose own runner was already out when theirs set off does not answer a run. From its cap, with their flag
  still on its way, it decides whether to run again: another decision, counted from its own cap (R-546). Where its
  next runner went back before that cap, with their runner out, the play is told from the second he went back, a
  double run, with the cap about to land said with it; where he went back before their runner set off, he was sent
  first too, and the team decides nothing until that next flag is in (R-854).
- The stand at a second is its holder once a cap recorded within that second has landed (R-546).
- Who holds the stand is read at the moment; a cap about to land within seconds is said with it, as context (R-547).
- A runner has not set off for a flag while he still carries the one before: his set-off is no earlier than his cap
  or his putting it down (2026-11-19; one player capping and going back single runs twice, R-485).
- A runner who turns for home, comes back to the fight and then goes sets off when he goes for good, not at his
  first turn (R-548). *As built:* he came back when he had left (an aggro bubble or more nearer home than where he
  turned, the leaving of R-464) and then gave up more than half of that ground; a short step toward home and back
  is no leaving.
- Whoever set off first is sending and the other is answering, by however little; a pair of runs is told once,
  never from the side of the team whose runner was already gone (his mark on hold v RACK 3:58, 2026-11-20). The
  two first flags, both from the gates, are the opening's (R-520). A card whose answer is before its run stops
  the run (R-460).
- A player who waits back at his flag spawn from the gates did not set off: a card says he waited back and when
  he took the flag up (his words on Men v RACK 0:51, 2026-11-20). A team's first flag that goes in over the other
  team's is said so: they capped first.
- A team's own next flag already up the field, carried or lying where it was put down and later taken up again,
  is said on the card (his words on Men v hold 2:07, 2026-11-20). A team that sends nobody while its next flag is
  already up is deciding with a flag in hand, not staying (R-553). A flag in hand and a double run are
  identified, never judged; whether either was right is tested as a hypothesis (R-1207). *As built* (round 11): the
  double run is read (ENGINE_NOTES 59); a flag in hand is stored, read by no play (ENGINE_NOTES 69).
- Who ran first is read on the same clock: the runner who turned for home first. A run is the answer to theirs only
  when its runner turned for home no earlier than theirs did (R-546, R-498; his words on hold v RACK 11:00,
  2026-11-19: hold sending an Earth Ele and RACK responding 11 s later, not hold deciding whether to run).
- The readings are checked by the timing ladder before anything is read from the advice (R-545): a runner sent
  sooner should be better off in flags, in the engine's tally and in the replay's own caps and boosts. A report,
  never a verdict; the 45 s read is kept there only.
- The better call is the one whose hard results at 90 and 180 s, priced by how much each moves the chance of winning
  the match, come out ahead among the nearest cases of other matches (R-538, R-294). A call is read only from 30
  plays or more out of 15 matches or more; under that, and where the range includes no difference, the verdict is
  "no clear difference" (R-538; REDESIGN.md "Verdict rules").

### The match report's model (R-943 to R-959; his words of 2026-12-01)
- A match starts at a chance of winning set by the builds, the line-up and the hall. Each kind of decision has its
  own time at which its result is read, and each kind of execution event its own (R-943). The times of the decisions
  are his, kind by kind, and stand where the measured Time X differs (R-984): their boost 30 s away 30 s; down after
  kills, the pit 60 s, footmen 90 s; up after kills, a push for NPCs 60 s, a backup flag 60 s; down at the main fight
  with our split out, send more 60 s, bring players back 60 s; up at the main fight, our split out, bring players
  back 90 s, their split in our base, a backup flag 90 s, fall back 90 s; overcap at once and run again after our
  cap 90 s; up with a runner away, fall back 90 s; the answer to a split 60 s; leaving before their base res 30 s;
  the defending answers to their split in our base 60 s. A kind he did not name takes the time of the same answer in
  its nearest named kind (Claude's, listed for him). Time Y of a death is 20 s, for every death (R-985). *As built*
  (`cases.py usual`, `his_time`): the base res is read at 60 s until its plays hold 30 s (Reading's).
- What a decision says in a report: "You made decision Y; it resulted in -15% WR; teams in similar situations
  making decision Y usually resulted in +10% WR", then the faults of either team in the window up to Time X. The
  same call usually gains and this team lost: the right call badly executed. It usually loses: the wrong call. It
  usually loses and this team gained: the wrong call and the other team's poor execution. No label of these is
  needed. Worse than usual with no fault found is said plainly (R-944). The gate behind the sentence asks whether
  the usual result of a call holds on unseen matches, how far off and which way (R-956). *Not built:* round 3,
  which is the model alone, in order: the price, the times read again on it, the weights and limit, the gate, the
  join, the ledger, the cards and advice list written once, the split spots read again (R-955, R-953, R-959).
- The numbers moments, a team held in its base and the boost are execution events with a Time Y, not decision
  cards; Discovery is folded into the weights and the faults-against-gap check (R-957).
- Round 2's team report keeps the form of a decision and the overall layout it has; its content may change (R-954).
  Its decisions are told in R-962's form (the guild's result, the usual result of the same call, the best other answer,
  the faults) and marked by him, shown only once R-947's check and the gate (R-956) have landed (R-990, amending R-954).
  The line gives what happened (kills, deaths, flag lead) and the team's result against the usual for its own call; a
  better call is named only where the data is clear (a kind whose verdict slope is clear of nought, the price call's
  job 3), every other kind the facts and its own usual only (R-1008, amending R-990 and R-982's point 5). A verdict
  the like spots cannot settle is said "about the same", the figure and its range one click behind (R-1004).
  The rule is by pair of calls (decided by Fable Analysis, his to overrule; `docs/fable/price-m7-read.md`, 1; under
  R-1008): a better call is named only for a pair whose own slope is clear above nought, in a kind whose slope is
  clear, with neither call's ruler gap clear at that window. A general fact about a pair (numbers after kills: stay and
  kill usually about 3 more than a push for NPCs or a backup flag) is not said on the line, nor on the tactics page: it
  is a finding of the data, checked again as matches are added (R-1013). "Send no flag" or "no runner yet" is a
  choice only if the runner (who has run its flags this match) is alive, or another who has carried a flag this match
  is alive and not in the fight; the flag is
  at home or in a living player's hands, and the run fits before their boost lands at the runner's usual pace; else
  "could not run", with the reason; a snared or pressed runner is judged by the same tests (R-1014).
  The route to the better call (R-1038, adding to R-1032): his hypotheses tested on their direct results (a kill,
  deaths, the flag in), each then priced; a hypothesis with too few cases to test is a result, not a failure; new
  hypotheses come first from the queue of tests waiting, then from a commentary of his and/or the blind situations he
  judges, not from rules he frames cold (R-1145, amending R-1038).
  A decision is told as a trade, and what it did is read as the same fight with those players back (R-1104). The
  direct results come first and the win chance is read from changes to them: each decision is stored as a trade in
  the game's own units, each side priced at that second after the one fit of the price (R-1055) and netted, and a
  decision is called wrong where its net is clearly below nought and that holds on matches not seen (R-1106). A split
  is priced with the players who answered it back with it, against the plain fight that would have been there; the
  same for a flag run that draws their runner out (R-1107, his working view, counted both ways before a play reads
  it). The answer to a split may also buy the ratio in its own fight and at the front (R-1103).
  One Opus builder drafts and runs each test from the checklist (`docs/WORKFLOW.md`, "Hypotheses"); Fable Analysis
  frames an unclear reason as a hypothesis, reads each batch before he sees it and decides what becomes an engine
  reading (R-1039). Testing restarted on 13 December beside the build, not after it (R-1144).
  The blind situations go to him on a page of the portal, where he marks his choice and his reason and the marks are
  saved to the repository; never in chat, and never with their sealed answers (R-1040).
  After each batch, the share of a stored report's decisions spoken to by a hypothesis that holds is counted; the
  situations aim at the commonest moments (R-1041). A call is judged also when the game is already tilted, its worth
  given in points as it was (R-1042). "The execution was lacking" is the team's deaths against what teams on those
  terms usually take, the usual-deaths yardstick (R-1043, R-1041).
  Usual deaths are usual for any team on those terms (R-1046). A situation asks what his choice is expected to gain
  and give up, from a tick list (kills, own deaths, our flag in, their flag or boost stopped, their NPCs, our NPCs
  kept, death penalty on them); each hypothesis names each choice's gains and costs, a verdict on each (R-1045).
  Made shorter by his 13 points (R-982, amending R-954's form): the opening is the chance at 0:00 and 1:00 only, and "what stood after" is gone; no flag situation on a split decision; the base res timing only on held in base, numbers, a death and the base res; the best alternative only; the Decision then the answer as the first two rows, both bold; a split in the order decision, the split, win chance, pit, morale, main fight; the trade folded into the result, saying which part is on the split and which elsewhere; deaths in a window folded, the counts in the title ("Deaths in this window: One 1, Crew 2"); "reaches at X"; "Mes/A is defended by Crew's Ritualist."; "Crew flagging on Mes/A"; less repetition; more colons ("Deaths: One 15, Crew 0").
- Like spots: weights measured for each kind of decision (snares matter for the answer to a run, little for push or
  backup flag after a wipe) and a limit on how far a like case may be, "no like spots" said beyond it; both checked
  on his marked cards before use (R-945, amending R-544's equal weights). *Not built:* round 3.
- No guild is filtered out of the like spots; teams are compared by strength gap, with no note in a report; the
  guilds behind each call are background for the model page only (R-949).
- What the price is (R-1001, R-1002): the chance of winning is what teams usually get from the position, not what
  best play could still get, so it falls when a Lord is threatened with help far away and the fall is charged to the
  decision; "unsure" may be said for a play most teams would not make. A change in the chance is tied to the play that
  caused it, and plays stacked in the same seconds each get their share. Where it steps late at a base res (the dead
  counted until they stand), the report says so in a clause and the win model is not mended for it now (R-1012).
- The price of a position: the win model's wide set, read mirrored, with no blend (R-981, "Go with wide"; it takes the
  stand-in's place once the switch has landed: the fit of record on a Train batch, the plays compared first). The fit of record lands with round 2 at its checkpoint, not before; until then the reports and Sentences use the wide set's held-out series of run 46888539663, mirrored (`winmodel-series`), and no play is built from it (R-983). Until the
  review had been shown to him the stand-in's was the one used and reported (R-904, R-946). The strength gap sets the
  starting level, which stays as it is; its weight may fall as the clock runs and the field shows who is better, and
  a report names the field as the reason a chance moved, never strength (R-972, amending R-946). After the candidates' run: one more fit of the kept changes together (strength with the clock, death penalty by player, a health lead, the monks' energy), then one switch at his word; no candidate is discarded (R-974). Before the switch a third set of fixes is tried in one run, each on top of those four: what happens to the monks, the tiebreak set against what the team behind can still do, strength learned from the match so far, a team held in its base late, a boost that cannot be stopped, deaths late, the fight state of the last 10 to 20 s; not the health lead by hall, not more matches (R-978). More inputs are wanted where they do not cost on the test, each tried alone on the base (the four with the tiebreak reached) before any are put together; an enemy killed with no res left is a death that leaves nobody alive on that team with a res skill recharged or a ready Res Signet (R-979). One last run then decides the price: the base as the line, and narrow (the base with the tiebreak on aggressiveness and a boost that cannot be stopped), mid (narrow with the main fight on the enemy half, the counts smoothed, NPCs killed late, aggressiveness and the Lord's health), wide (mid with an enemy dead with no res left and a dead monk) and wide blended with the stand-in (the weight chosen on nine groups of matches, scored on the tenth); the switch goes to the widest that is not worse than the base clear of nought, whole and to 26:00, and keeps narrow's last two minutes, and the blend is taken only if it clears the same rule, since it makes every figure two-part (R-980, amending R-979's one combination). The run picked the wide set and he took it; the blend's gain stays a lead for later: what the stand-in knows that the wide set does not (R-981). The last minutes are not a fault to mend by a rule: from about 26:00 the report shows the chance with how unsure it is and the two ways the match can still turn, built after the price is switched (R-975, R-977). A team report's opening shows the chance at 1:00 (R-976). The checks (calibration by stage and gap, lag, missing
  inputs) are Reading's, round 2's, and go ahead of its Phase B: the aim is a win model that beats the stand-in
  (R-963). A logic pass is part of it (R-964): symmetry, strength, timing, direction and selection tested without
  him, then a match walked with him (notes 45).
- The price's blind spots (R-996, R-997; notes 45, "The blind spots"): what the clock makes certain is to be in the price before it lands (the numbers as
  they will stand after the next base res; morale with a boost no flag can stop already in it), and a Lord under threat is read from position (the
  enemy's damage dealers and monks at him, the pit's NPCs left, his health, the seconds his defenders need). Each is a candidate tested held out on the
  record before round 2's checkpoint; what is kept goes into the fit of record there (R-983). No play is built from a candidate.
- What the price is to carry, from his answers on the walks: a death ressed quickly is taken back but not all the
  way (the death penalty, the res used, his energy, the time down: R-965); a flag lead is worth a little (the player
  given up for the run) until a boost, which is worth much more and counts when it lands; no rule for a "safe"
  boost, the rise before it is read from the data (R-966); whether an NPC is worth more late is a check, not a
  correction (R-968).
- A flag call is judged at the end of its exchange, never at a fixed time after it: when the last runner is in or
  stopped (both flags in: the later arrival), the boost that follows told beside it as a fact (R-986, amending
  R-967). *As built* (`cases.exchange_end`): read at the first second of the every-30-s record at or after the end;
  the result at the exact second is Reading's to record.
- The worked examples' form is approved (R-987); a loss is laid on execution only where a fault was found in the
  decision's window, and with none the sentence says "a fair call, but no fault found" (R-993). Where like spots do not stand round a spot the usual result is
  still given and the gap is not said on the report; like spots are found with the chance of winning weighted more
  (R-988; `cases.CHANCE_WEIGHT`, measured by `cases.py level`).
- A decision's sentence names the guild, never "you", and carries the why: what teams in like spots usually got for
  the call in its parts and what this team got, before the faults (R-962).
- Whether the faults found explain the gap between a result and the usual one is tested for each kind of moment;
  a few of the largest moments with no fault found are shown to him at each checkpoint (R-947).
- A ledger gives every win point of the steady price from the starting chance to the end once, to a decision, to
  execution or to "not explained"; overlapping windows are not counted twice (R-948, R-1009). The steady price is, at
  each reading, the middle value of the seven readings centred on it (15 s each side): a spike healed within 15 s is
  not movement to explain and stays an execution row; verdict windows keep the price as it is (R-1009). Coverage is
  the share of the chance's movement given to a named play and a named cause, counted on the steady price (R-1003,
  R-1009); how well the winner is foretold may be shown beside it, and is not coverage. *Not built:* round 3. The coverage grid's count
  at a checkpoint becomes the ledger, and each of its rows has four states (R-958; `docs/PLAN.md`, 12).
- One worked example for each kind of moment is approved by him before more of the model is built (R-950).

## The numbers advantage (not a decision family of its own: R-557)
- Where it comes from: both teams' men away are set against each other, like with like, and what is left over gives the
  reason, or both reasons (R-1228). Both teams' runners are counted back first: an advantage that is only a runner
  away is the flag run's and has no row (R-1230), and so is his walk back from his cap, until he is back with his team (R-1231). *As built*
  (ENGINE_NOTES 73, 84): back is counted in a fight with a team mate in it, or within casting range of a team mate for 12 s, from when he comes there;
  passing one is not being back, nor are team mates beside him at the cap whom he leaves. A runner who has capped
  and stays to hold the stand makes no disadvantage by the flag run (R-1233); once his run is over a
  short-handed fight is simply a numbers advantage, his walk back after the hold too (R-1234).
- Counted in each fight (R-1234: "just count the number of players in each fight"; R-1111, R-1216): every fight that holds both
  teams has its own numbers, not only the fight holding the main team. Two or three on a lone split player or a flagger is a
  numbers fight (his words, 18 December). A fight that is a split's defence is told once, in the split (R-483); a player counts in
  one fight only, one answer a second (R-519). *As built* (`common.NUMBERS_BY_FIGHT`, ENGINE_NOTES 83): a reading with half or more
  of the fight's players on a split or defending it is the split's, but the players standing there through it count from when they
  came (R-350); where two fights' rows overlap, the fight holding more players is the first.
- A split that is back with its team counts in the fight (R-1094, R-1249): once a split's group is merged with the rest of its team in one
  fight, its players and its defenders there count in that fight's numbers. The split itself is told as before. *As built*
  (`common.SPLIT_MERGED`, ENGINE_NOTES 85): the rest of the team is those never on the split and those who have left it (dead, or 12 s more
  than 1,600 from everyone still on it); one who has dropped off and not yet left it makes no merge.
- A numbers advantage from kills is a state and a matter of execution, not a decision: the team up keeps trying to
  kill and follows the team down; the team down's choices (stay, footmen, the pit; how long to try for a res) are
  close to forced and of little weight in the data (R-557). The numbers that are decisions are those a team chose
  to make: a runner (the flag family), a split or a collapse (the split family). Big advantages (three or more
  kills, a wipe) stay a later decision.
- For the execution list (R-557): the res (how soon it is tried, what stops it), giving ground a player down, the
  conversion of an advantage, and fights in general.
- A res that gets off (a res signet, Death Pact Signet and the like) ends a numbers advantage from kills (R-552):
  a res that levels the fight ends it if that team takes no death in the next 12 s; a death inside 12 s and it is
  the same advantage (R-555). *As built:* a dead player alive again more than 3 s off the base res; he is counted
  in his fight at once, and a new stretch with the same side up within 10 s is the same situation.
- His words for the calls, kept for the split family (R-551). Team up: stay and kill, push into their base for
  NPCs, push their flagger, run a flag for a backup, fall back and reset. Team down: stay and fight, fall to
  footmen, retreat to the pit, trade with a split; with splits there are more (collapse, send more on the split).
- A call is judged only against like spots (R-556): a team's call follows the spot it is in.

## Energy (R-664 to R-689; built in the order of R-689, the reading first)
- In the situations and the hypotheses, a monk's energy is counted with his single high set and given as one total
  figure (R-1044); every backline monk's pool is 62 (R-1075). Energy is one pool shared by the weapon sets (R-1050; **Tested**, knowledge/mechanics.md): the
  figure is what he shows plus the difference in maximum only where he shows more than 0; at 0 on a lower set the
  pool is hidden under it, so the figure is carried from his last reading above 0 with his regeneration since, never
  more than the difference. The same holds for the engine's scale (R-667, R-668). Energy denial takes at most what
  is shown when it lands. *Not built:* energy.py still adds the difference at 0 (the next engine round).
- The engine reads gvg.report's energy estimate, the least and the most energy a player can have every two seconds,
  from the file beside each replay (R-664). It is an estimate with bounds, and every reading from it says so.
- Whose energy: the monks' first; the midline's too, which for energy is the Ritualist, the Mesmer, the
  Elementalist, the Necromancer and the smite monk; nobody else's, the Ranger and the Paragon included (R-665,
  R-670, R-675).
- What it is for (R-666): monk casting efficiency, an execution measure that needs no energy record, placed against
  the same monk role across all matches (R-671); an excuse for execution (monks out of energy cannot save a target;
  a midline out of energy, rarely, is why a team does not kill); and an input to decisions, as the energy of the
  monks in that fight, a team's own and the enemy's each a factor.
- Energy is read on the double high scale, what the player would have on his double high set, 72 at most for a
  monk: every monk carries one (R-667, R-668); the midline is read on it too (R-686), Elementalists carrying one as
  monks do (R-697).
  *As built:* what he shows plus what the change of set would add. Death penalty and morale move a maximum by their
  share of the base 20 energy only (+2 at a full boost, -3 a death), on every set alike, so the change of set adds
  the same at any morale. An Elementalist's maximum holds his Energy Storage and falls with Overcast, so his is
  read from the set he holds.
- Low is no set point where energy is an input to a decision: it is read from the data, decision by decision
  (R-669), at every decision of R-688 at once (R-684; not the Lord push or a held team), with the fight's monk energy kept as the average, the lowest monk
  and the number of monks (R-683). Pressing the fight or allowing a stand-off is no decision for now (R-691); offensive or defensive Mesmer and midline
  play, and whom a Mesmer drains, are execution (R-692).
- At the base res, monk energy is said beside the danger zone's 300 damage line, never in its place (R-690).
- Energy is not read at their boost (R-694); at "our flag just in" only the enemy's monks are read (R-693); at our split the
  call is stay and kill or fall back once on a split, read by the split's own monks only, where it has one (R-695).
- A split already out stays or falls back each time defenders, a collapse or the whole team reach it; falling back is
  leaving the enemy's ground (giving ground inside their base is staying; joining their own main team is falling back),
  read 20 s after they reach it, a split that dies inside those 20 s told apart (R-696).
- Out of energy, for the excuse: a monk under 20, a midline player under 15, on that scale (R-681, R-682, R-686).
  *As built:* out for certain where even the most he can have is under the line, possibly out where only the least
  is. At a death the monks read are the backline monks in the dead player's fight a second before it; at a failure
  to kill, the midline of the team that had the job, a player out where he was out for half the stretch or more.
  With it, where the energy of the minute before went: what he had, what he spent on casts, what the enemy took,
  what came back. An excuse says what was so, never why a player died.
- A useful cast: healing landed plus damage prevented for the energy spent, Divine Favor counted, removals a
  count apart; a prot that prevented nothing bought nothing, the attacks a skill blocked excepted (Aegis, and any
  skill that blocks); no "not needed" measure (R-678, R-679, R-687). A cancelled cast costs its energy and is shown apart, as a bait that worked or energy burned
  (R-680).
- Energy denial is read: energy the enemy took is no fault of the monk's, and whom a Mesmer drains belongs to
  playing offensively or defensively (R-685), read as execution (R-692).
  *As built:* Energy Surge and Energy Burn from their damage (7 and 9 a point), Mind Wrack a point a skill, Power
  Leak, Shame, Guilt and Malaise from the skill's own figure (not sure); whom a team drains is two execution
  measures, the points taken and the share of them from their backline monks.
- A monk out of energy is mostly a monk who spent it: energy denial is common on bars and small beside what casting
  costs (R-700).
- A match with no energy record keeps its place, energy blank (R-672).

## Degen as damage
- Degen counts in every damage amount; who is in which fight, a stand-off, who is hitting whom and who killed a
  player stay read from hits and casts (R-649, R-655). The amounts are gvg.report's (R-638, R-661).
- A Vampiric weapon's upkeep is no damage. Degen credited to nobody is in what a team took and in no player's
  damage dealt. The Miasma of Isle of Meditation is ignored (R-677).
- The danger zone of a base res: 300 damage a player in the minute before, hits and degen (R-676, amending R-615).

## Execution (R-701 to R-784; the plan is in REDESIGN.md, "Execution"; every why, the rules and the lists of skills in `docs/EXECUTION.md`)
- Execution is read for each team on every kind of play, in the unit the play costs: a death or a kill on a kill
  attempt, seconds of flag time on a flag run, NPCs on a split that is there to take them (R-909, R-910); at 28:00
  the unit is aggressiveness (R-632, R-634). The attack's setups are a why on a spike that failed, and a figure over a play
  (R-911); a setup may be on the caster himself (Wearying Strike, Golden Fang Strike: R-918; Wounding Strike is not
  checked, too rare, and stays a figure: R-994). NPCs balled is read on Dervishes only, not on Warriors (R-995, R-1201): a ball is one swing landing on two or more NPCs, at least one a knight or footman; archers with archers and the bodyguard with the Guild Lord cannot be balled and are not counted against a team; good play is the team that made the most damage by balling a knight or footman with another NPC (R-1200; *as built*, round 11, ENGINE_NOTES 63: his swings and the damage they did are stored on the play; whether a second NPC was in reach is not in the replay). A
  Mind skill that missed its bonus is a fault where the caster's energy with what a double high set would have added
  to the set he held (30 off a wand and focus, 32 off a staff, 42 off a shield set, 10 off a single high: R-667's
  scale) would have been more than the target's, whoever the target is and whether or not the caster showed a high
  set (R-915, amending R-911). Each team's decisions and execution are told together, each team apart, the mirror of
  a play as each team's own entry (R-912). Every part of a report, read or not, is a row of the coverage grid
  (`docs/PLAN.md`, 12; R-913), checked at a round's start by four questions and at a checkpoint by a count (R-919).
  The readings of round 2, with what R-916 added, are specified in `docs/opus/execution-round2-draft.md`.
- A flag run is saved by interrupts, removals and preventions, the runner's own among them (R-910, R-922): a snare or a
  knockdown cast at the runner that a ready interrupt could have stopped is a fault, and any other listed spell at
  him not interrupted is a count, not a fault (R-942); the fault is the runner's team's whoever had the interrupt ready, the row naming
  who had it (R-951); a player's Pin Down can be interrupted (R-727),
  an archer's is read from the outcome (R-909). A removal that was ready and came late is a fault: late is more
  than 50% slower than the usual wait from the first chance to the removal landing (2.1 s, so 3.15 s), and the
  record says how much slower in per cent (R-941); a monk who cast something else first is no excuse (R-961); where the record shows the removal took another condition, the
  monk is not at fault; a monk out of range is not at fault for the cast (whether he could have stood in range is
  positioning, round 3: R-923; for any player it is his own casting range of the enemy his defensive skills were
  needed on, as RACK's Mes/A out of range of Men's Stand Mesmer at Men v RACK 3:37: R-1182, parked, a stored fact when
  built, not a fault). The runner's defence on a pusher is a chance each time it is ready over the push.
  Good play is said for the team that made it: the runner's hex on the pusher, a team mate attacking the pusher,
  Energy Surge on pushers balled together, a quick removal, a prot ahead of a burst.
- The skills these readings go by are six groups, each a rule over the skill tags with named exceptions (R-921;
  `docs/opus/round2-lists.md`): speed on a run; a Cripple or slowing hex taken off; a knockdown stopped; defence on a
  pusher; the setups that change a spike (tier 1, Chest Thumper among them at his word); setups as figures (tier 3).
- Execution is read for both teams over the whole play (R-710); each kill attempt only up to its own outcome, the
  death or the save, so it is read before the result (R-299). The enemy's execution is scored, never a fix.
- A spike is one package: its damage, the strip on its target and the pressure on the target's monks (interrupts,
  knockdowns, Daze, energy). How close together each part must land is measured, never guessed (R-701, R-708).
- A wrong target is damage or control that does not serve the play's objective (R-702). The objective is the play's
  job: to kill is offensive; to hold, survive, defend a split or be held in base is defensive (R-709). Defending,
  Mesmers interrupt damage and the frontline stops their frontline's damage; killing, monks over warriors.
- Offensive or defensive Mesmer and midline play is execution, not a decision (R-692).
- A death account says whether the target was healed at all while monks had energy and skills available (R-703); a
  monk healing another player under pressure at the time is "busy on" him, not available (R-711).
- A fault is a missed chance: something there to be done that was not done, or done out of time. Faults are not
  priced or ranked; each kind is checked once on unseen matches that taking the chance goes with doing better, and
  every missed chance of a checked kind in a play is listed (R-713). Each is shown with what it would have stopped
  or added, measured, not ranked (R-734). A fault he rules by name stands whatever the check shows, the check's
  result beside it; a ruled kind that reads backwards is brought to him (R-744).
- Which misses are listed: a defence miss (prot, heal, interrupt on a spike skill) only on a spike that killed and
  in the death accounts; an attack miss (strip, pressure on their monks) only on a spike that failed (R-714). A
  chance taken in time by a team mate is no fault for the team, and is not listed against the one who held back (R-715);
  taken means the cast landed: it finished, and before the death (R-797). A monk's own prot or heal on himself is a
  chance as any other monk's is (R-796).
  Faults that belong to no kill attempt (balling, Flail lock, area damage, a trigger walked into) are always listed, on
  the play's row, by kind, with a count and an amount (R-745).
- The kinds checked (stage X3, 2026-11-25, on unseen matches): a prot, a heal and an interrupt on a spike skill missed by the defence may be told
  as faults; a strip missed by the attack reads backwards and pressure on the target's monks shows no difference, so pressure is never told as a fault (R-713, R-285); a missed strip is a fault by his ruling, on a spike that failed (R-729, R-744): listed on every spike that did not kill where a prot was on the target and a strip was ready and in range, the check's result said beside it; a strip that took a prot off in time is said as good play.
- Where a fault is said (stage X4): at a death. The three checked kinds are all the defence's, so a fault is listed
  only where a player died (R-714): on the spike that killed him, a prot, a heal, or an interrupt on one of the
  spike's skills, each in the 1.5 s from the first big hit (an interrupt from 3 s before it); on a death with no spike
  (under 400 on him inside 3 s), a prot or a heal from the start of the heaviest 2 s on him, until the pressure attempt
  replaces that reading (R-749). On a play: the deaths of
  its own players inside it, then the enemy's apart (R-299). The losing team recorded dying as the match ends is no
  death. How many of a side's spikes killed and its damage are context, never a fault.
- A play's own outcome (stage X3): a split holds when nobody on it dies (R-517, R-523), and for its defence the same
  seconds are a split player killed; a push on a flagger stops their flag, and the flagger's team gets it in. Checked
  on unseen matches: a split holding goes with what the defence does to it and, of its own doing, only with not
  casting into a ready interrupt; the split's own damage and control read backwards and are never faults (R-285).
- Monk casting efficiency places a monk by his bar and against monks whose team was hit as hard; Aegis, Protective
  Spirit and Aura of Stability are counted apart, their energy out of the points (R-704).
- Also execution: how soon a res is tried and what stops it, giving ground a player down, converting an advantage,
  environment areas such as Druid's Isle's healing water (R-712, R-557, R-314), and a team held in its base (R-621).
- Time to react (R-716, R-748): a chance counts only if 200 ms of reaction and the skill's cast time fit before the
  outcome. The clock starts at the cast's start for an interrupt and at the first big hit for a prot or a heal; a prot
  cast before the hits is taken (R-085). A caster inside his own aftercast or knocked down cannot act; Daze doubles his
  cast time. A monk who is himself under a spike (R-747) or under pressure (250 or more in the 2 s before, R-790) is not
  available to another player, for a prot or a heal (R-793), as a busy monk (R-711).
- An interrupt is a chance only on a skill worth interrupting (R-727: the approved lists, `docs/EXECUTION.md`, the
  engine's copy `data/model/interrupt_worth.json`), by an interrupt that can stop that kind of skill, where the skill
  took at least the 200 ms and the interrupt's own time to land (R-742, R-750): a spell's cast time; half an attack's
  activation or swing (Distracting Shot and Savage Shot a quarter second, arrow flight left out). How long the skill
  took is the replay's own record of that cast (an attack skill lands halfway through its swing).
- Casting into a ready interrupt is a fault only at a death (R-789, amending R-743): the cast was interrupted, the
  skill is on the list, and it was caught inside the kill attempt that killed a player of the caster's team (R-793). Elsewhere it is context: counted for every player over the match,
  non-monks included, for the report. As read: the fault is a backline monk's (R-743), said on that death.
- Moving and kiting (R-746 as amended by R-806): the knockdown from Bull's Strike and the Cripple from Harrier's Grasp
  are faults; kiting is otherwise no fault ("Coward!" too, R-719, R-078). Should have kited is not read: withdrawn
  (R-806, with R-792). Crits and extra damage while moving are context.
- Faults by his ruling (R-744): balling, more than 1 player hit by one cast that reaches adjacent foes, nearby foes or foes in the area (R-722,
  R-787; a lasting effect on the ground is never balling, R-793); Flail up over 2 s
  with nothing in melee reach (R-724); attacking with Empathy on (the warrior's when
  defensive, the monk's for not removing it when offensive, R-736); casting with Backfire on (the midline; never with
  Spirit Bond on, R-737); casting into Shame or Diversion, attacking into Clumsiness or Ineptitude (R-739); Frenzy,
  Frenzied Defense or Primal Rage up during an attempt (R-740, R-768; Healing Signet's armour penalty is context); Deep Wound not removed on a spike target or to prevent a death, Daze
  left on another monk (R-725); any condition left by a non-monk who carries removal (R-726). Standing in area damage
  (R-735, R-803) is set aside for now and not read (R-807).
- An even 8v8 or 7v7 with no other job: both teams are read as trying to kill (R-731, R-781); an even main fight of 6v6 or fewer
  while a split is out has its row too, read the same way unless a play of the main fight itself (its players half or more of its
  team's side of the fight) gives it another job (R-914, amending R-868; built on `round2-reading`). Question 3 (why a team that should have
  killed did not) is read over the whole numbers advantage (R-732). The enemy doing well is shown as their credit,
  apart from our faults (R-733). Cut-offs (too deep, monk following, nothing in melee reach, the floor of a burst on a
  hurt player) are set from the data (R-741); the pressure line is his (R-779).
- A kill attempt by damage is a spike or a burst (R-780 as amended by R-805). A spike: 400 or more on one player inside
  3 s. A burst on a hurt player: a burst inside 3 s that takes most of the health he had as it began (two thirds of it
  or more, and 200 or more, the share and the floor from the data, kept by R-786; what a hex did to him for attacking
  or casting through it is left out). Both are read for the prot and the heal; a missed interrupt on a spike skill is
  a fault on a spike only (R-805), and a death is told as the one or the other.
- Position readings (R-804, R-808, R-809): too deep is 1,000 or more past his own front line (from the 564 counted
  matches, R-741); a backline monk past his front line is told only where he followed a too-deep player, himself 450
  or more past it; both are whys, never faults, until they pass on unseen matches. An attacker on another target is
  not read as a why of a failed spike (R-809).
- At the spike itself (the catalogue's section B; the match report's readings, R-810): a skill the enemy has disabled
  (Power Block, Power Lock, Complicate, Blackout, Signet of Humility, Diversion's longer recharge) is not ready; no
  enchantment can be cast on a target under Shadow Shroud, so an enchantment prot not cast under it is no fault (a
  party-wide enchantment, Shield Guardian, is read as landing all the same: Claude's reading); a monk under Shame has
  no spell on an ally. Each missed prot and heal is told with what it would have done and the latest start that would
  still have saved him.
- A pact kill (R-783): the caster of Death Pact Signet dies the next time the player he resurrected with it dies
  inside 120 s. His death is a why of its own, read from that player's death; no chance is read on it. A death with nothing landed on
  the player in the record lists no fault (R-783).
- A pact death carries no death penalty (R-884). Morale is the replay's own record (`state.morale`), which holds it
  so: a team's morale, the eight summed, is not its deaths times 15.
- A death's faults are counted the same way everywhere, every fault line it shows: Deep Wound left, a missed or late
  prot or heal, a missed interrupt, the shield set, a trigger fault, positioning, a cast into a ready interrupt
  (R-883). The head keeps "Missed:" (R-821) and names each kind of fault line below it. *As built:* the head is made
  from the death's own lines (`execution.FAULT_LINES`), and the rows' `faults` counts the same lines.
- A job to kill with no kill attempt made is said as a fact; a fault of its own on a numbers advantage only if it
  passes the check on unseen matches (R-782).
- What a missed prot would have stopped (R-784, R-785, R-791): each prot's own rule, as he approved it skill by
  skill, over the hits that landed on the player from the second the prot would have landed: what it stops, what it
  heals, and on a death whether he would have outlasted what landed (told only where the sum explains the death). An
  upper bound. A prot is a skill with such a rule: Spirit Bond is one (it only heals), wards and spirits are not, and
  Protector's Defense, the shouts and chants are never a missed chance.
- The sum of a kill attempt, as read (R-734): his health at the start, in points; what landed (hits by their players,
  hits by their NPCs, degen, Deep Wound's cut: it takes up to 100 of his health as it lands and gives it back as it
  ends, R-885); what was healed (as it landed: overhealing apart); his health at the end; and what the parts leave
  over, shown as what the replay did not record (health he got back, damage he took), so that the line adds up; the last damage of a death is counted whole, and what it did past nought is said (overkill). A prot that landed and blocked nothing is said under "Success" (R-827, R-888). What was stopped before it landed is gvg.report's estimate, where it has
  a recap. Beside a missed chance: what a cast of that skill gave that player on average this match.
- A pressure attempt, as read (R-741, R-749; the line is his, R-779, R-1065): a player at or under 55% of his own maximum health (R-1076, amending R-1065's 60%; built with the fit, 225 flat until then) for a second
  or longer with 90 or more landed on him by the
  enemy in 3 s, hits and degen; it ends at his death, when his health is back above the line, or when nothing has
  landed on him for 6 s. A death with no spike is read from it (R-749); a death that is neither is read from the
  first thing landed on him after he was last above the line.
- An even 8v8 or 7v7, as read (R-731, R-781): eight a side, or seven a side, in the largest fight on the map, which
  is no stand-off, for 12 s or longer at that one number, in the seconds no play of either team covers. Execution only.
  The even fight is no play of its own (R-1034, amending R-1015 and R-1016): a fight lies under every decision, a
  decision sets its terms and the fight is where it is carried out; R-1015's start and end conditions fall away.
- A fight (R-1197, his design; restating R-1034 with the fight as the record): every fight, whatever its size, is one
  account of how it was won or lost, in his ten parts: spikes offensively, spikes defensively, interrupts by the
  team's need, shutdown defensive, shutdown offensive (Shame, Migraine, Cry of Frustration among it), cleans (no Deep
  Wound; Blind and Cripple only on frontliners, Blind on rangers and spear paragons), reses, monk output, damage
  output (against players of that or similar bars), monk energy; with the terms it is fought on, the dying player's
  own play, and kill attempts that are not spikes under parts 1 and 2. Each part against the usual of the top third of
  players (by the team's strength rating, for each kind of bar), judged by category of build faced only where that
  differs. One fight runs for as long as the kind of game stays the same (R-1213): both teams keeping eight; 7 v 7 with
  neither capping the first flag; a flag game at about 7 v 7, each run's figures kept underneath; 7 v 7 with a solo split and its
  defender. A new one starts when that changes: a split of several leaves, a collapse, a wipe and base res, the Lord push. A death
  answered by a res does not end it (R-1204, 옷옷옷옷 v cope 0:20). No tiny fights, and missed ones are fine; small split fights
  are stored and shown only where something happened. The engine stores each part as events with the second and the player,
  damage prevented among them (a blocked attack as what that player's attack usually hits for, R-1215); where a fight is cut is the report's setting. Who can cast on whom (R-1110) is a fight of the second, not its edge.
  It stores each side's deaths and its terms, no word for the winner (round 15). A shortfall is a reading, not
  advice, until its test shows it. *Not built:* round 12, PLAN 8 item 6; the parts and the marks are stored, not the fight (batch read 25); falling back is a mark, not an end.
- The faults read from the records with the skill tags (stage 3 of the catalogue), as read: a knockdown by Bull's
  Strike (the knockdown names it); a Cripple at a melee hit by an attacker with Harrier's Grasp up, no other Cripple
  skill cast on him then; every hit Empathy did to him (the warrior's fault or the monks', by his team's objective);
  spells finished through Backfire (no fault for a backline monk, never with Spirit Bond on); a spell lost to Shame, a
  skill used into Diversion; Daze on a backline monk with a removal ready on another and none cast; more than one
  player hit in one tenth by one cast that reaches adjacent foes, nearby foes or foes in the area, or by one scythe
  attack (R-787); Frenzy, Frenzied Defense or
  Primal Rage up while hits of a kill attempt landed (Aggressive Refrain is context, R-788); Deep Wound still on a target at the outcome with a
  removal ready on a backline monk in reach. Whys, never faults: what a spike went into (blocks, spell immunity),
  Deep Wound against the first big hit, a damage player in reach who hit another player.
- Question 3 is asked where a play's job is to kill and on every numbers advantage from the side that has it (R-732),
  over every kill attempt made in it, spike or pressure.
- The parts of the sum a skill can act on (the skill tags, `data/model/skill_tags.json`, R-765): adds damage, stops
  damage, heals, prevents enchantments, removes, slows, disables, drains energy, cuts healing (Deep Wound and the like,
  R-753), stops disables (knockdown immunity, R-755). Making enchantments or conditions expire faster counts as
  removing them (R-754). "More energy than the foe" is a trigger (R-756).
- Empathy, Backfire, Spiteful Spirit, Visions of Regret, Clumsiness, Ineptitude and Wandering Eye add damage and stop
  damage; Soothing Images and Spirit Shackles stop damage (R-757, R-758). Not interrupt skills for the engine:
  Clumsiness, Ineptitude, Wandering Eye, Lyssa's Haste (R-757, R-759). Drain Delusions is energy denial only, Power
  Drain an interrupt only, Power Leech and Power Leak both (R-760).
- Each tagged skill is read, context only or ignore (R-765); a skill with no tags is counted and listed by the run,
  never read as doing nothing (R-767, R-460). Context only for kills and deaths: speed boosts (they
  bear on flag runs and on how fast defenders collapse, R-761), resurrection skills (covered by res interrupts and
  numbers, and still worth interrupting, R-762), energy skills (R-763).

## The rulings no other page cites: where each stands (R-398 item 2, R-870)

Every ruling in the register is either cited on a current page (this one, `docs/EXECUTION.md`, `docs/ENGINE_NOTES.md`,
  `docs/REDESIGN.md`) or named here, once, with where it stands. The register keeps every line and is never
  renumbered; this section is replaced in place. The standings are Claude's judgement (R-870), his to turn round.
  Counted 2026-11-29: 223 rulings of 780; the rulings of that day are on the pages they changed. R-1096 to R-1109
  (2026-12-08) are each cited on a line above (flags, splits, counting players, the decisions and their price), so
  none is named here. R-1112 to R-1114 (2026-12-10) are cited under splits and collapse; R-1115 is process, below. R-1028 and R-1116
  (2026-12-11, what Fable reads and runs itself) are process, below. R-1117 to R-1122 (2026-12-11 and 12, his answers to Fable Analysis 39) are each named
  once below, under "Round 8's answers". R-1123 (amending R-1108) and R-1124 (2026-12-12) are cited under
  splits, above. R-1146 (2026-12-13, the documents clean-up) is process, below; R-1147 (round 8 lands with one row
  owed) is named once below, under "Round 8's answers". R-1148, R-1149 (amended by R-1151), R-1151 and R-1156 (2026-12-13) are cited under flags, above;
  R-1150 (the tested results as a page on the Model tab), R-1152 and R-1153 (the advice list folded in, its page
  dropped), R-1154 (the Lord push choices on round 10's list), R-1155 (no Train batch at round 9's checkpoint) and
  R-1157 (the results list's sort) are process, below. R-1164 and R-1165 (the stay's end and start) are cited under
  flags, above. R-1166 to R-1168 (the stay into the engine with no Train batch, round 9 waits, the fit after the readings),
  R-1169 and R-1171 (the grid's new row and the rows to join, in PLAN 12), R-1170 (Men v hold, review key g2-572c),
  R-1172 and R-1174 (a split's start at the parting) are under Splits, above; R-1173 (falling back) is process: each
  time a main team goes home is stored with its facts and called nothing (`facts3.giving_ground`, ENGINE_NOTES 57).
  R-1179 (withdrawn by R-1187), R-1180 and R-1181 (his tell for the play for 28:00, why a team comes off a Lord) and
  R-1184 to R-1187 (one Lord play, the final one, with no clock; everything else on a Lord the result of its ordinary
  play; "hit the Lord or hit players" not a call; the in-between kind gone), with R-1212, are cited under the Lord push, above; R-1213 under
  execution, above; R-1214 (round 12 goes ahead) is process;
  R-1182 (the runner's half, parked) under execution, above.

- **His GvG knowledge, on the tactics page** (68): R-020 to R-022, R-024 to R-033, R-035 to R-039, R-041, R-046,
  R-060 to R-077, R-079 to R-084, R-086, R-087, R-112, R-113, R-115, R-117 to R-119, R-124, R-126, R-144, R-145,
  R-149 to R-152, R-157 to R-174, R-180. How the game is played and won, in his words: the flag game, power plays and
  kills, monk play, splits and collapse, pit NPCs and the Lord, builds. Each is a **Denning:** line of
  `knowledge/tactics.md` (the id in square brackets on the ruling) and overrides everything there; two carry no id:
  R-061 (a power play is any numbers advantage), read under "The numbers advantage" above, and R-180 (the situation
  cards are hypotheses for the data to test), which is about that page itself. It is not copied here: this page holds
  what the engine reads to, and where a measured reading of the new engine says the same thing its definition is under
  its own topic above. Where a reading comes to contradict one of these, the two are put to him (R-195, R-235);
  neither is changed without his word.
- **Which matches count** (4): R-001 to R-003, R-005. In force: strength and line-up ratings on every stored result,
  game facts from every replay, commentary matches trained and flagged as chosen. The line itself moves from 1 to 6
  September (R-864, when built), with three early games kept as tests only (R-866). A stored replay counts only
  once a Train batch has taken it in (R-901: `data/model/counted.json`, written by `batch.py add` alone); one fetched
  since is read by no run.
- **The old engine's measurement and model rules** (80), each given its standing when the old kinds were retired
  (R-893, R-894; Claude's judgement, his to turn round, R-870):
  - *Kept, in force in what stays* (33). The win model and its calibration: R-143, R-176, R-199 to R-202, R-211, R-153
    (footmen read as footmen lost), R-178 (the hall as a variable; the families match halls by flag-run length), R-273
    (the period as context; readings checked by month and by strength band). Strength, gvg.report's Elo and its player
    groupings: R-175. The deaths model, which the win model reads as who is winning the fight: R-212 (its solo healer,
    group with no healer, own morale and allies in area; the pit inputs went with the NPC nodes). Measurement rules
    that live on in the layers the new engine reads: R-043 and R-044 (the runner's measured speed and the capture chance
    at a numbers difference, in the scoreboard's flag model), R-088 (Blind as time spent Blind), R-091 and R-092
    (pressure beyond damage, a player a play), R-128 and R-129 (snare strength), R-179 (the right strip and the right
    hex valued from what was in range), R-207 (the forensics position window), R-330 (cast prevention by the casts it
    punished), R-290 and R-331 (the directions of the execution measures, carried into `execution.py`'s list), R-264
    (an input that marks the situation is said so, in the execution readings), R-194 and R-262 (context and state are
    adjustment, never a fix). Kept as tests and outputs: R-215 (his link, Blind on the enemy frontline: read at every
    run as the execution readings' time their frontline spent Blind and defensive Blind), R-232 (the answer exemplars,
    in METHODS.md), R-272 (the end product is a query: `ask.py`), R-274 (the goal test, as each family's held-out advice
    test; its blind test went by R-843), R-047 and R-213 (commentary variables, `comms_vars.py`).
  - *Retired with the old engine* (47). The TQs, the chunk reports and the snapshot: R-004, R-156, R-203 to R-206, R-231.
    The old decision kinds and the usual play: R-042, R-090, R-130, R-270, R-271, R-279 to R-281 (their questions are
    the families' now, R-292 on, and family 4's: the play for 28:00 or the Lord). The old node models, their inputs and
    signs: R-048, R-089, R-093 to R-095, R-127, R-154, R-155, R-208, R-214, R-260, R-261, R-263, R-278, R-282, R-288,
    R-289. Discovery, the learned links, the causal map and its chains: R-195 to R-197, R-209, R-210, R-216, R-217, R-265,
    R-276, R-286 (Discovery is built again on the families once new training batches are in: REDESIGN.md, "What
    waits"). Values against matched moments: R-198 (a result is priced by the stand-in or the win model now, R-538).
    The engine's old pages on the Model tab: R-287 (the model page stays, R-873). Retired earlier by a later ruling:
    the blind test (R-284 by R-843), kiting in the model (R-283 by R-863). Not built and waiting: R-291 (healing on
    the pit NPCs by which NPC and what kind of heal: REDESIGN.md, "What waits").
- **Process, carried by `CLAUDE.md` and the notes** (35): R-006, R-190 to R-193, R-218 to R-230, R-233 to R-239,
  R-266 to R-269, R-275, R-277, R-470, R-490, R-647, R-648, R-660, R-663, R-859, R-865, R-870, R-1115 (round 7 builds
  no Step 8), R-1146 (the documents clean-up of 13 December: pages trimmed, nothing deleted, every ruling and section
  number kept; `CLAUDE.md` cut, lifting WORKFLOW's "left as it is"), R-1028 as amended by R-1116 (Fable reads output an Opus session produced and runs only one-game
  checks itself; in `docs/WORKFLOW.md`, "Holding these rules" (5)), R-1150 (the tested results shown on the Model tab
  as `docs/fable/RESULTS.md` stands, results only, no report wording; Report lane), R-1152 (the advice list folded into the results list as hypotheses Fable writes), R-1153 (the advice
  page dropped from the Model tab; Report lane), R-1154 (the choices inside a Lord push: R-1030's proposal for round 10), R-1155 (round 9's checkpoint one trial, no Train batch, R-1055), R-1157 (Fable Analysis 56's sort of the results list applied). How Claude works (the
  goal, no guessed weights, white box, every why from data, the report after a batch, terms, one bundled change, the
  model page, the readability test, how his marks are used) and his decisions on the order of work. Each is in force
  in the words of `CLAUDE.md` or of `docs/ENGINE_NOTES.md`, sections 1 to 7, 9 and 30 to 35.
- **Closed** (21): R-007, R-008, R-250 to R-254, R-338, R-345, R-419, R-420, R-455, R-467, R-473, R-475, R-503, R-518,
  R-525, R-529, R-531, R-582. Answers on one match or one round of marking whose rows have since been rebuilt and
  marked again, questions dropped, and the golden moments' own rules (the page is gone, R-454). Nothing is carried;
  his marks themselves are in the review key.
- **Round 8's answers** (7), each standing as follows (Claude's judgement, his to turn round, R-870). R-1117 (hold v Dz
  1:28 to 3:50 is Dz's split of one, hold's Ritualist defending: his "c)"): a test of the split reading, carried as review key
  p5-1's open check for round 8 (round 7's own loss, its chase reading); not yet a definition under splits, as round 8 reads
  the chase first. R-1118 (card 15, "Just not a clear reading that I can make"): closed, no fault named; p5-15 carries his
  words. R-1119 (card 17, "No one attacking and it's short"): no cut-off is built (R-465); the facts beside a second fight
  are stored in round 8 and ten quiet ones go to him at its checkpoint; p5-17's open check stays. R-1120 (round 8 "Yes"):
  process (the round's plan is Fable Analysis 39's read 2). R-1121 (within spell range, a long walk apart: "I think a) ... I think it actually
  might be c). But not sure."): read as (c) by Fable Analysis 40, confirming R-1110 (within casting range
  is one fight, wall or no wall); nothing goes in, and the straight line between players stands. R-1122 (a death with no monk in range: "maybe we just measure for now", with his rule of thumb):
  measured, not judged; the report states the facts at the death, and his rule of thumb is a measure, not a reading.
  *As built (round 9, R9-2; ENGINE_NOTES 44):* `no_monk.nearest_did` stores what the nearest backline monk was doing,
  the gap and whose move made it, his energy, and the rule of thumb's parts each as its own field, with no fault word.
  R-1147 (round 8 lands with HC v cope 1:58, f1-3d0f-13, still read wrong): an exception under R-494 for this row and
  this landing only, amending nothing; spent: round 9's defence reads the row right and it has left the owed list.
- **Definitions of the new engine not yet under their topic** (20): R-326, R-328, R-332, R-333, R-336, R-337, R-343,
  R-344, R-346 to R-349, R-352, R-353, R-361, R-366, R-367, R-413, R-415, R-659. Footmen reach and the halls, the play
  for 28:00 or the Lord, what a boost is worth, the flag read from where each carrier is, a pinned team, a double run
  by a player already home, "on time", under pressure and low team health, a back cap, a lone player on the enemy's
  ground, the stand-off's figures, the NPC damage table. To be written into their topics above, each checked against
  how the branch measures it (*As built*); until then the ruling's own words stand.
