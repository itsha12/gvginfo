# Data reference

What `CLAUDE.md` names and does not hold: read the part a task needs. Moved word for word from `CLAUDE.md` on
2026-12-13 (the documents clean-up, R-1146; R-871's data reference).

## Skills, mechanics, match data and the site's data (from CLAUDE.md, "Answering questions")
- Skill facts come from `data/skills.json` (PvP-legal skills only; split skills use their "(PvP)" version).
  Query it with a short Python script instead of reading the whole file into context.
  Fields: id (in-game id), template_id (id used in template codes), name, prof, attr, type, elite, energy, adrenaline,
  sacrifice, upkeep, overcast, activation, recharge, desc (ranges written a..b = rank 0..15), prog (values at ranks 0-21),
  causes, removes, prevents, requires, target, range, aoe, flags, notes (wiki bug/anomaly notes), icon.
- Denning's own tested notes live in `data/skill_notes.json` ({skill id: [notes]}). They override the wiki.
- Site home page is Schedule (`#/`); Recent matches is `#/matches`.
- Mechanics and formulas: `knowledge/mechanics.md` (one document, a heading per topic; `knowledge/README.md` says where
  each old page went), with `gvg-rules.md`, `guild-lord.md` and `guild-halls.md` beside it. Lines starting
  **Tested (date):** are Denning's own in-game results and override everything else; the Misc heading holds tested
  findings that fit no other.
- Damage/DPS math: `tools/gw_calc.py`. Show assumptions (ranks, armor, weapon, crit chance, modifiers).
- Template codes: `tools/gwtemplate.py` (encode/decode; maps PvP ids to template ids automatically).
- His saved bars: `data/templates.json` (folders → templates → variations, each with a template code).
- Match data from gvg.report (estimates from an in-game observer; AT/mAT matches it recorded):
  - `data/matches/YYYY-MM.json`: one record per match; players have n (character name), pos (party slot 1-8 as on
    gvg.report), p/s (professions), bar (8 in-game
    skill ids), full (all slots observed), attrs (effective ranks where known), dmg, heal, taken, prev (damage prevented),
    deaths, kd (knockdowns dealt), intr (interrupts landed), cond/hexr (removals), hp, weapons, and
    sk = {skill id: [casts, damage, healing incl. Divine Favor, prevented, knockdowns, interrupts]}.
  - Summaries: `data/recent.json` (lineups in party order), `data/builds.json` (families → variations with codes and
    derived runes), `data/guilds.json` (per guild: record, maps, usual lineup per map by party slot, players, recent
    results), `data/players.json`,
    `data/skill_stats.json` (per-skill totals; divide by casts for per-use averages), `data/meta.json` (per month).
  - Per-minute player rates use full match length. Character names are not accounts.
- Wiki change log after each skill refresh: `data/wiki_changes.json`.
- gvg.report sometimes records split skills by their original id (e.g. Soul Twisting 1240, "Coward!" 869) instead of
  the PvP id; `aggregate.mjs` translates them with `template_id_map.json` before building anything. Raw match files
  may still hold original ids — use the same translation when querying them.
- Bar order everywhere: elite first, then the build family's skills from most to least common (then attribute, name),
  so variations line up. Done in `tools/gvgreport/aggregate.mjs` (`orderBar`).
- Runes: derived from bonus ranks (+1 Minor, +2 Major, +3 Superior, +4 Superior + headgear). When Denning gives runes or
  insignias for a build, put them in `data/build_gear.json` (by family id or exact code); they replace derived runes.
  gvg.report doesn't resolve runes or insignias.
- Tournament schedule, map rotation and flux: `assets/js/schedule.js`. Source of truth is the Guild Wars Wiki only:
  wiki.guildwars.com/wiki/Automated_tournament (AT-A/AT-C start times in UTC by weekday, monthly map rotation) and
  wiki.guildwars.com/wiki/Flux (flux by month, changes 07:00 UTC on the 1st). Times stay in UTC and are shown in
  Eastern time only (no UTC shown). No AT-B. Don't use gvg.report for schedule data. Rows are "evenings": a start
  between midnight and 6 a.m. is listed on the previous day's row (Denning's preference). The Next MAT tile: the third
  Saturday of the month (the wiki), at 16:00 UTC (Denning's own time, 11 a.m. Eastern, noon in daylight time: the wiki
  gives none; July 2026's later start in the stored matches is left alone, R-810).
- Build themes (`theme` in builds.json): core = skills on 70%+ of a family's bars, optional = the rest on 5%+.
- Guild usual lineup (`guilds.json`): a lineup the guild actually played, chosen as the one sharing the most builds with
  their other games (per map too), so it never shows combinations they never ran; plus their most played full lineups.
- gvg.report endpoints: `/api/players` (directory, paged), `/api/tournament-rankings?period=all` (guild Elo),
  `/api/guilds`; the probe workflow lists the rest (branch `probe`, `endpoints.txt`).
- Combat-minute stats: `data/player_combat.json` from gvg.report `/api/player-categories?period=all` (fetched by
  `tools/gvgreport/player_stats.mjs` during "Update matches"): per character c (combat ms), m (matches), x (totals for
  damage, kills, assists, healing, prevented, cleanses, interrupts, fake casts, damage taken, knockdowns taken, deaths,
  distance). Only leaderboard-qualified characters are included.
- Match replays: trimmed gvg.report replays live on the `replays` branch (not main): `index.json` lists them,
  `YYYY-MM/<report id>.json.gz` holds one match, `maps/<map id>.json.gz` holds map outlines. Format and field meanings
  are documented at the top of `tools/gvgreport/replay_trim.mjs` (times in tenths of a second of match time). Fetched
  by the "Fetch replays" workflow from `replays/requests.txt` on main. Read them with a short script, never whole.
  Beside each replay, `YYYY-MM/<report id>.x.json.gz` holds what the trim leaves out (format at the top of
  `tools/gvgreport/replay_extras.mjs`; `x` in the index is its version): gvg.report's flag objects (R-481), Lord damage
  record (R-632), what each prot did, degen, interrupt attempts and death and spike-save recaps (R-636 to R-639), and its
  energy model (each player's least and most energy every two seconds; the engine is to read it, R-664). It uses the replay's agent numbers and clock. A new version of it fetches both payloads again and writes
  only that file: a stored replay is never written again. On the branch the engine reads it through `Match.extras()`
  (`tools/replay_analysis/extras.py`: an `Extras`, with `lord_record()` for gvg.report's Lord record by the second;
  `python3 extras.py cover` counts what every stored match holds). A match with no file stops the reading (R-460):
  fetch the `replays` branch again. Read so far: the flag objects, the Lord record, degen and energy; the rest is listed under
  "The engine on the new trim" in `docs/ENGINE_NOTES.md` (section 8).
- People: `data/aliases.json` = {"people": {"Person": ["Character", ...]}}, edited from the Players page (tick names,
  assign). Use it when Denning asks about a player by their person name.

## Which matches count, data integrity, strength and Elo (from CLAUDE.md, the engine's rules)
- Matches count from 6 September 2026 (R-864):
  replays before `common.TRAIN_FROM` are left out of training and of replay benchmarks, and new picks start at
  `common.PICK_FROM` (7 September); strength and lineup ratings still use every result (METHODS.md "Which matches
  count"). Three earlier games which hold rows he marked are kept as tests only (R-866; `common.TESTS_ONLY`): a full
  run reads them (`common.read_ids()`) and the gates score them; they are in no case, figure or training set
  (`common.counted` takes them out of a plays file). Games in which a team fields a henchman are out the same way
  (R-476, R-477: `data/model/henchman_games.json`; run `integrity.py henchmen` on the branch after replays are
  fetched). Use `common.replay_ids()` for any new replay pool.
- Data integrity first (`integrity.py`, inside `Match()`): match length repaired, pit NPCs never seen in a replay added
  from the standard roster (2 knights, 2 archers, Bodyguard, Lord; 3 archers on Isle of Solitude), unobserved Lord damage
  left blank. Strength is the measured blend of the guild's fitted rating and the lineup who played (`strength.py`,
  `lineup.py`); `lord.py` rebuilds Lord health; `fightstate.py` gives who is winning the fight, from the
  deaths model of `nodes.py` (the one node model left, R-894). gvg.report's player directory and guild Elo are synced to `data/gvgreport/`
  (`tools/gvgreport/directory.mjs`); its player groupings are merged into aliases.json with Denning's assignments
  winning (`merge_players.py`, additions under `gvgreport_added`). Today's Elo table must not train the model (it
  includes later results): `strength.py` rebuilds that Elo in time order.

## Speed and the cache (from CLAUDE.md)
- Speed: `cache.py` keeps every "without this match" model and each match's prepared data (keyed by the engine code);
  run `cache.py sync pull` then `cache.py warm` at the start of a session and `cache.py sync push` after building.
  Never refit a held-out model directly: use `WPModel.heldout` and `nodes.heldout_node` (10 fixed groups of matches,
  `cache.FOLDS`). Cache keys are by layer (`cache.py info`): an edit to a measurement module invalidates prepared data,
  an edit to a report module (learning, modelpage, ask, cases, story) nothing. Run training
  batches on GitHub with the "Train batch" workflow (METHODS.md "Train batch on GitHub"), not in the chat.

## Match analysis, in full (from CLAUDE.md)
- Replay analysis toolkit: `tools/replay_analysis/` (`replaylib.py` = Match class: positions, groups, sides, carries,
  build-based role names; `report.py <report id> [builds phases stand npcs lord deaths totals]` = the standard review
  tables). Start every match review from `report.py`, then dig into specific moments with `replaylib`. Improve these
  tools rather than writing one-off scripts, so later reviews reuse what was learned. Deep reviews start from
  `analyze.py <id>` (scoreboard, fights, findings), then `fights.py <id> fights`, `scoreboard.py`, `report.py` and
  `episodes.py`. Judge flag position with the scoreboard's flag lead, never from who holds the stand. Thresholds live
  in `common.py`; findings and situation cards cite tactics line ids (`F1`, `S18`...), kept stable.
- Match analysis: `knowledge/tactics.md` is the general model of how GvG is won, organized by situation (win
  conditions and edges, macro vs micro, builds, splits, main team and pit, flag game, kills and timing, late game,
  spikes, monk play, interrupts, positioning, situation cards, open questions). **Denning:** lines override everything. Use it to judge
  decisions and to answer "what should they have done" questions, with a confidence level.
- `knowledge/match-reviews.md` holds one entry per reviewed match (summary paragraph, decided by macro, micro or both,
  deciding moments, what comms or commentary added). Match tags such as [Men v Team] link the two pages.
- After each review: add the entry to match-reviews.md; turn its lessons into general **Claude:** lines on
  tactics.md under the right situation, each ending with match tags as evidence; when a new match contradicts a line,
  revise it rather than adding a second one; add Denning's answers as **Denning:** lines (no dates). Keep the tactics
  page a model, not a log: merge duplicates and keep match detail on the reviews page.
- Every "why" is answered with data (Denning): `forensics.py` answers the questions behind a death (position, prots and
  whether they were the right kind, interrupt pressure on the healers, damage off shield sets, both teams' damage
  output, peel, casting into ready interrupts and cancelling, conditions and their removal), each placed against the
  same role in every stored match (`data/benchmarks/forensics.json`); `events.py` explains the smaller events (flag
  swings, survived spikes, pit NPC losses, splits); `execution.py` tells every kill attempt and every death by its
  whys (`docs/EXECUTION.md`). METHODS.md
  "Answer exemplars" shows the depth expected. When a question can't be answered from the data, say so and add the
  measurement to forensics.py rather than guessing.
- Commentary and comms: claims (paraphrased, never transcripts) in `data/commentary/<source>.json`, lined up with
  `timeline.py`; the variables they suggest are measured in every match by `comms_vars.py` and the supported ones move
  into the model and onto tactics (METHODS.md "Commentary and comms"). Denning: the new variables matter most.
- Insights must be about decisions and consequences, not correlations. End each analysis with specific questions for
  Denning.
