# Item 4's hand-in read (Fable Analysis 28, 8 December 2026)

Read: `r6-flags/checks.md` whole. Checked myself, from the stored flag objects of the two games (`Match.extras()
.flag_objects`): where and when each flag was put down in SKT v Team and One v ohno. Not read: the code of r6-flags
0f3c6e52; ENGINE_NOTES 49 and 51 as changed; the other three checks against the replay.

**Verdict: the hand-in passes and the builder was right to keep the replay's reading.** Two of the checks I wrote
were wrong, and one of them is inside R-1095 as filed. Section 4 has the corrections; section 5 has the two items
for Denning, in full.

## 1. The two checks that did not hold: my errors, confirmed from the flag objects

- **One v ohno (1036f735).** One's flag was put down 212 from the stand at 0:52.1 and was back at One's spawn at
  0:53.6. It was not "lying at the stand from 0:52". ohno's flag was put down before the clock (-0:33.9) 2,098 from
  ohno's spawn and 3,709 from the stand, and lay there until 4:10.7. So from 0:54 to 4:10 One's flag is at home and
  ohno's lies in ohno's base. One held its flag in hand at the stand from 0:32 to 0:52 with nothing capped.
- **SKT v Team (ca9fff05).** SKT's flag was put down at 0:11.0, 2,828 straight-line from the stand and 6,021 from
  SKT's spawn, and was back at SKT's spawn at 0:23.5. "About 2,800 out of its base" was wrong: it was about 2,800
  short of the stand.

**A flag carried before the clock and left lying in its own base: mine to decide, not a question for him.** It
reads "on the ground", as the builder has it, because that is where it is; the place it lies in is stored beside
(its own base, the field, the stand, the enemy's base). For R-1014's test ("its flag is at home or in a living
player's hands") and for keeping eight (R-1095) a flag lying in its own base counts as at home: a team has it to run
with. And `next_s` is read for it from the flag object's place, which the extras hold, not left unread: check the
flag objects against the carried positions on a sample of matches first (R-707). Listed under "Decided by Claude".

## 2. hdm v Men, H18 at 3:53: not an engine fault; his word has a second sense

At 3:53 Men's backup flag is in hand at the stand and Men cap at 3:54, so second by second Men are the team further
along. His call ("hdm still behind, gaining slowly") is true across the exchanges, and the captures show it:

| hdm takes the stand back after | Men take it back after |
|---|---|
| 68 s (Men 0:29, hdm 1:37) | 10 s (hdm 1:37, Men 1:47) |
| 66 s (Men 1:47, hdm 2:53) | 13 s (hdm 2:53, Men 3:06) |
| 30 s (Men 3:06, hdm 3:36) | 18 s (hdm 3:36, Men 3:54) |

Men's holds shrink (68, 66, 30) and hdm's grow (10, 13, 18). hdm is behind and gaining slowly. So "gaining" is two
readings: who is further along its run this second (built), and whose holds are growing from one exchange to the
next (not built). The second needs one stored figure a capture, the seconds the stand was held before it was taken
back, on `cap_links`. It goes to him as question 2 below before it is called "gaining" anywhere.

## 3. The builder's "Decided by Claude", and three things to mend

Agreed as built: `next_s` and `gaining` read a flag at home or on the ground; `gaining` only while a flag is out on
one side at least; the walk to a flag at RUN_SPEED and the carry at CARRY_SPEED (speed skills are not read: say so
in the notes); `gaining` in `decisions.py` taken from this function, the old one kept beside.

TOWARDS_S = 3 s: accepted as a smoothing of "towards" that judges nothing. It is a new constant: name it in
ENGINE_NOTES 49 with what moves if it is 2 or 5, on the development set.

To mend on the branch, by the same builder:
1. **"In hand at the stand" at SKT v Team 0:10 to 0:11.** The flag was put down 2,828 from the stand at 0:11.0, and
   at 0:08 the carrier was 19.4 s away. That is not at the stand. Say which area the word reads. It must mean he can
   cap from where he stands (the capture's own reach), not a labelled area round the stand: keeping eight, zugzwang
   and the backup flag (his line F2) all turn on it. Count how many of the 1,017 captures, and of the 119 small
   ones, have the flag "in hand at the stand" further than capture reach.
2. **Every capture is a link.** 119 captures are left out of the chains because the lead moved under 0.15 (the flag
   in hand was already counted as a full flag), One v ohno's first capture at 5:08 among them. A chain is of
   captures: store the link, with its small size marked. The lead's own counting of a flag in hand (R-408) is not
   changed here.
3. **`next_s` for a flag put down before the clock**, from the flag object's place (section 1). And on `cap_links`,
   the seconds the stand had been held when it was taken (section 2).

## 4. Corrections to what is filed (documents; the co-ordinator's to file)

- **R-1095's example.** It says "One's flag lying at the stand from 0:52, ohno's at home until 4:10". Replace with:
  "One's flag in hand at the stand from 0:32 to 0:52 with nothing capped, then put down and back at One's spawn at
  0:53.6; ohno's flag lying in ohno's base, where it was put before the clock, until 4:10". His sentence stands as
  he said it. Whether his reading of the game changes is question 1 below; mark R-1095 "example corrected, his
  confirmation asked" until he answers.
- **`docs/fable/round6-list.md`, item 4's checks**, and **`docs/fable/round6-item5-design.md`** section 6 (One v
  ohno "0:52 to 5:08, One's flag at the stand, ohno's at home"): the same two corrections; SKT's flag "put down at
  0:11 about 2,800 short of the stand, back at its spawn at 0:23.5, never picked up again".
- **WRONG-TURNS, one line (mine):** "8 Dec 2026. Two flag facts put to him and into R-1095 unverified (One v ohno:
  'One's flag lying at the stand from 0:52'; SKT v Team: 'dropped 2,800 out of its base'). Read from the carriers'
  positions and a guess at what a put-down means; the flag objects, which the engine holds, were not read. A flag
  put down near an enemy is returned to its spawn within a second or two. Found by the item 4 builder's checks. The
  rule: a fact about a flag is read from the flag objects before it is put to him."

## 5. For Denning (two items, in full)

**1. A correction to what you were told about One v ohno, and a question.**
Replay: https://gvg.report/report/1036f735-ead5-51d8-a1d5-51011f898559#map, 0:32 to 0:54, then to 4:10.

What I told you on 8 December was wrong. I said One's flag lay at the stand from 0:52 and ohno's flag was at home
until 4:10. What the replay holds:
- One's Mesmer stood at the stand with One's flag in hand from 0:32 to 0:52 and did not cap. He put it down at
  0:52, and it was back at One's spawn a second and a half later (a flag put down is returned when an enemy picks
  it up).
- ohno's flag was never at its spawn in the match. ohno's Warrior carried it before the doors opened and left it by
  ohno's back door, and it lay there until ohno's Necromancer picked it up at 4:10.
- From 0:54 to 4:10 neither team ran: One's flag at home, ohno's lying in its base. ohno capped first, at 5:08.

You answered: "If I was One, I would have capped that flag because ohno didn't even have a flat to cap so they One
wasn't in zugzwang". On the true facts I read that as:
- 0:32 to 0:52: One has the flag in hand at the stand, ohno has no flag near. Not zugzwang; One should cap.
- 0:54 to 4:10: both teams have a flag to run and neither runs. Both are keeping eight, and the play is the fight
  (R-1095).
Options: (a) yes, that reading is right; (b) no (say how you see the 20 seconds at the stand, or the three minutes
after). Recommended: (a).
One thing only you can say: is leaving the flag by the back door before the doors open a usual thing (a shorter
first run), to be read as a flag at home?

**2. "Gaining" at hdm v Men 3:53: did you mean across the exchanges of caps?**
Replay: https://gvg.report/report/0f1fd794-46cd-5fb1-a661-a7ec5f1cbadd#map, 3:36 to 3:54.

Your call there was "hdm still behind, gaining slowly". The engine now reads gaining second by second: the team
further along its run while it is not ahead. At 3:53 that reads Men, because Men's backup flag is in hand at the
stand and Men cap at 3:54. Your other three calls in that game agree with the second-by-second reading.

Across the exchanges your call is right, and this may be what you see in a game. Each time Men capped, hdm took the
stand back after 68, then 66, then 30 seconds. Each time hdm capped, Men took it back after 10, then 13, then 18
seconds. Men's holds are shrinking and hdm's are growing.
- (a) Yes: "behind but gaining" is also said across exchanges, when each of our holds is longer than the last and
  theirs shorter. The engine stores both: this second's reading and the trend of the holds. *Recommended.*
- (b) No: you meant something else at 3:53 (say what you were looking at).
- (c) The time is a few seconds off and the call belongs to another moment.
What to weigh for (a): the trend needs at least two exchanges before it says anything, so it is silent early in a
game.

## 6. Decided by Claude (his to overrule)

- A flag left lying in its own base reads "on the ground" with its place, and counts as at home for whether a team
  can run (R-1014) and for keeping eight.
- Every capture is a link of the chain, a small one marked.
- "In hand at the stand" means within the capture's reach.
- TOWARDS_S = 3 s stands, with its effect counted.
