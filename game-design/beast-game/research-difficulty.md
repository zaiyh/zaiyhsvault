# Game modes, time limits and difficulty: research + proposal (2026-12-18)

zaiyh: the game has changed a lot since Easy/Medium/Hard were set. Make the modes and time limits fit the theme and
make sense. **This is a proposal. Nothing is built.**

## What we have now (game.verse.in ApplyMode)
| | Easy | Medium | Hard |
|---|---|---|---|
| Stops to win | 3 | 6 | 12 (the last is always His Nest) |
| Seconds per stop | 90 | 75 | 60 |
| Seeds needed (+1 per extra player) | 3 | 4 | 5 |
| Beast walk / chase (cm/s) | 160 / 420 | 210 / 500 | 300 / 650 |
| Solo lives | 2 | 2 | 1 |
| Starting bottles | 2 | 1 | 0 |
| Gives up a chase after | 3 s | 4.5 s | 6 s |
| Keep-quiet click window | 1.5 s | 1.2 s | 0.9 s |
Player speeds measured: run 547, mega sprint 775 (short), crouch 245.

### Problems
1. **Hard turns every dial at once.** Less time, more seeds, a beast faster than your run (650 > 547), no bottles,
   one life, 4x the stops. Each alone is fair; all together probably make Hard unwinnable. Nobody has won it yet.
2. **Same timer on every map.** 90 s on a small farm and 90 s on a two-floor hospital (stairs, rooms, lockers)
   are not the same challenge.
3. **No build-up inside a run.** Stop 1 is as hard as the last stop. The story says the train is heading into his
   territory, but the game doesn't feel like it.
4. **Lengths are lopsided.** Easy is over in about 5 minutes; Hard is about 15–20 minutes of 60-second stops.
5. **The names don't say anything.** "EASY / MEDIUM / HARD" could be any game.

## What similar games do
- **Phasmophobia:** each level changes a few clear things (setup time before the first hunt, sanity drain, hunt
  length) and pays more (x2 / x3 money). The top level adds a twist (the ghost moves rooms more often) rather than
  just bigger numbers.
- **Alien: Isolation:** easier = slower, less adaptive alien, easier to distract and hide from. Hard = the alien learns
  your favourite hiding spots. Nightmare = new behaviour (vents, sniffing you out), scarcer resources and less HUD help.
- **Granny:** Practice (no Granny, learn the house), then Easy, Normal, Hard and Extreme. She gets faster, and each
  level adds an extra lock on the door (more work, not just less time). On Extreme she outruns you unless you sprint.
  A bonus day acts as an extra life on Easy.
- **Lethal Company:** the quota rises every round, so a run builds to a climax. Community mods tie the deadline to
  how much there is to collect, so the timer is always "just enough".

What they share: **change a few dials per level, add new behaviour at the top, let resources run short rather than
time, build up inside a run, and pay more for harder modes.**

## Proposal
### 1. Names that fit the train (the HUD still shows the plain level)
- **DAY TRAIN (Easy)**: "He's sleepy." 4 stops.
- **NIGHT TRAIN (Medium)**: "He's hungry." 6 stops, ending at His Nest.
- **LAST TRAIN (Hard)**: "He's starving." 8 stops, ending at His Nest.

### 2. The run builds up ("he's getting hungrier")
Every stop after the first: beast +4% speed, +5% hearing, and +1 seed every second stop. The HUD line says
"HE'S HUNGRIER" at each stop. Stop 1 on Hard is about Medium's mid-run.

### 3. Time per stop from the map, not the mode
Time = base + time to walk to the seeds and back (gen_stops already measures distances) + 20 s for two-floor indoor
maps. Then the mode multiplies: Easy x1.3, Medium x1.1, Hard x1.0. The timer reads "TRAIN LEAVES IN".

### 4. Fewer dials per mode, one new behaviour on Hard
| | Day Train | Night Train | Last Train |
|---|---|---|---|
| Beast chase speed | 420 (slower than your run) | 500 | **550** (equal to your run: lose him at corners or with a mega sprint, not on a straight) |
| Lives (solo) | 3 | 2 | 1 |
| Bottles at start | 2 | 1 | 1 |
| Seeds at stop 1 | 3 | 4 | 4 |
| New behaviour | eye warning HUD on | as now | **checks the lockers you used before**; no eye warning HUD; longer blackouts |
| Seeds banked | x1 | x2 | x3 |

### 5. A no-beast "Station Tour" mode
Walk every map with no beast to learn the layout, lockers and seed spots, like Granny's Practice. Good for kids and
first-timers, and for zaiyh's map checks.

### 6. Measure before tuning
Log every stop's result (time used, seeds, caught or not) per mode as BT|RESULT. After about 10 test runs, tune the
numbers so each mode lands where we want: Day Train ~80% wins, Night ~50%, Last ~15%.

## Sources
- GameSpot, Phasmophobia difficulty levels explained: https://www.gamespot.com/articles/all-phasmophobia-difficulty-levels-and-differences-explained/
- Kinetic Games, Phasmophobia Nightmare update: https://kineticgames.co.uk/news/phasmophobia-nightmare
- PC Gamer, Alien: Isolation adds Novice and Nightmare: https://www.pcgamer.com/uk/alien-isolation-update-adds-novice-and-nightmare-difficulty-levels
- TweakTown, Alien: Isolation new difficulty modes: https://www.tweaktown.com/news/41792/creative-assembly-adds-two-new-difficulty-modes-alien-isolation/index.html
- Steam forums, Alien: Isolation difficulty and AI (player reports): https://steamcommunity.com/app/214490/discussions/0/1484358860944655658
- Granny wiki: https://granny.fandom.com/wiki/Granny_(game)
- Speedrun.com, Granny all-difficulties guide: https://www.speedrun.com/granny/guides/2sk4o
- Thunderstore, Lethal Company QuotaBasedDeadline (deadline from quota): https://thunderstore.io/c/lethal-company/p/Hibyhii/QuotaBasedDeadline/
- Thunderstore, Lethal Company ProgressiveDeadline: https://thunderstore.io/c/lethal-company/p/LethalOrg/ProgressiveDeadline

## Are the time limits too short? (measured 2026-12-18)
Average round trip from the train to the nearest seeds and back. Straight lines x1.4 for walls, doors and stairs,
300 random seed drops per map, no hiding time:
| Seeds | Running (547 cm/s) | Crouching, quiet (245 cm/s) |
|---|---|---|
| 3 (Easy) | 35–49 s | 79–110 s |
| 4 (Medium) | 44–57 s | 98–127 s |
| 5 (Hard) | 50–62 s | 112–138 s |
Fastest maps: hospital and farm. Slowest: ward, mine, mansion, cemetery.

- **Easy, 90 s:** OK if you run. Playing quietly, which is what the game asks for, it runs out on about half the maps.
- **Medium, 75 s:** can't be done quietly on any map (98+ s needed). You have to run the whole way, so he always hears you.
- **Hard, 60 s:** even running non-stop it is too short on most maps (50–62 s), with no time left to hide.
**Yes, too short.** The timer forces running, which works against the stealth game.

Proposal: the time = crouching round trip for that map and seed count x a mode factor, rounded to 10 s.
Day Train x1.5 (about 120–170 s), Night Train x1.3 (about 130–170 s), Last Train x1.1 (about 110–140 s). That leaves time to
hide once or twice; Hard still forces some running.

## Built (2026-12-18, zaiyh: "we'll go with that"; compiles 0 errors, NOT PLAYED YET)
- **Every mode rides all 13 maps**, with His Nest always last (zaiyh: same number of maps in every mode; only the
  beast changes). A full run is now about 13 stops x 2–3 min, roughly 30–40 min.
- **Modes:** DAY TRAIN (EASY): chase 420, 3 lives, 3 seeds, 2 bottles, time x1.5. NIGHT TRAIN (MEDIUM): 500, 2 lives,
  4 seeds, 1 bottle, x1.3. LAST TRAIN (HARD): 550, 1 life, 4 seeds, 1 bottle, x1.1, no eye-warning text, 9 s
  blackouts, and his sweeps check the hiding places used earlier in the stop first. Banked seeds count x1, x2 or x3.
- **Hunger:** across the run he gets up to +20% speed and +30% hearing, and needs +2 seeds by the end. The ride says
  "HE'S GETTING HUNGRIER...".
- **Timer per map:** gen_stops measures each map's crouching round trip for 0–9 seeds (Trip). The stop timer is that x
  the mode's factor, rounded up to 10 s, minimum 60 s.
- **Station map board** at every stop by the landing (blender/board_maps.py, station_board.py, import_board.py ->
  Board/SM_Board_<map>). It shows the stop's map, you-are-here, the train, the hopper and the directions. Each round a
  glowing yellow ring 13 m across goes around each dropped seed, shifted up to 7 m so it shows the area, not the spot.
- **Spare-seed revive (zaiyh's idea):** bonus seeds go into a run-long SPARE pot (shown on the HUD). Whenever someone
  would be out for good (solo: last life or missed the train; team: nobody freed you in 30 s, or everyone caught),
  the pot pays ReviveCost = 5 (placeholder; zaiyh sets the price) and they come back at the train door.
- Log: BT|STOPRESULT per stop (mode, lap, need, got, seconds, caught, lives) and BT|SPAREREVIVE.
- **Not done:** the Station Tour mode (needs a 4th door in the lobby), and the in-world door signs still say EASY /
  MEDIUM / HARD (the HUD shows both names).

## Lobby + Station Tour (2026-12-18, compiles 0 errors / 21 warnings, NOT PLAYED)
- **Door signs:** now read DAY TRAIN, NIGHT TRAIN and LAST TRAIN (test/lobby_signs.py). decorate.py must NOT be rerun
  whole: its cleanup deletes every STD_ piece, including posters and the start button that it doesn't rebuild.
- **Rule boards and trophy wall** redrawn for the new modes (blender/signs_art.py). The textures had to be reimported
  directly; importing the FBX kept the old ones.
- **STATION TOUR door:** a small archway in the end bay left of DAY TRAIN (UE y -1792, Verse Left > 1536), with a TOUR
  sign above it. Mode 4: no beast (parked under the map, no brain, no catches), the timer is the trip x 4, and it
  banks no seeds or wins. The plant that stood in that doorway is removed. A pillar partly hides the door from the
  middle of the hall.
- Not saved yet when this was written: UEFN had a dialog open. Save the level before the next build.
