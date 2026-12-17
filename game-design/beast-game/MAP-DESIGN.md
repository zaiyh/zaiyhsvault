# Beast Train: map design research + what to change (2026-12-17)

## What good horror maps do (games like ours: Dead by Daylight, Piggy, Lethal Company, Alien: Isolation)
1. **Loops, no dead ends.** Stealth/chase maps need tall things you can run around so a chased player is never trapped (stealth level designers, DbD "tiles").
2. **No dead zones, no god spots.** Big open stretches with nothing to break sight = certain catch; spots that are too safe kill the fear. Strong spots belong at the edges, weaker 50/50 ones in the middle (DbD player consensus).
3. **Risk grows with distance.** The best loot is far from safety, so the walk back is the scary part (Lethal Company: Titan near the ship vs Dine's long walk back).
4. **Prospect and refuge.** Places where you can watch the monster safely (refuge) next to open ground you must cross (prospect).
5. **Hiding only works before he sees you.** A hiding spot saves you only if he was not already chasing you.
6. **One landmark per map.** A tall thing you can see from anywhere, so players know where they are and where the train is, even in fog.
7. **Light leads the way.** Lit paths pull players along; the dark is where the fear is (Left 4 Dead, Outlast 2).

## Our 12 maps, measured (from bt_stops.verse; play area 32 x 40 m)
Dead = share of the map more than 7 m from anything taller than 2.5 m (nowhere to break his line of sight).

| Map | cover pieces | tall | ground covered | dead zone | median seed from hopper |
|---|---|---|---|---|---|
| Foggy Farm | 13 | 10 | 40% | 10% | 19 m |
| **Last Gas** | 11 | **6** | 15% | **46%** | 22 m |
| **Camp No-Sleep** | 15 | 6 | **63%** | 7% | 17 m |
| Main Street | 16 | 6 | 20% | 1% | 27 m |
| Frozen Yard | 12 | 11 | 32% | 1% | 23 m |
| The Old Mine | 14 | 14 | 52% | 0% | 21 m |
| Graveyard | 19 | 15 | 11% | 10% | 27 m |
| Scrapyard | 16 | 15 | 46% | 0% | 28 m |
| Dead Carnival | 12 | 9 | 27% | 11% | 25 m |
| **The Hospital** | **5** | **4** | 8% | **35%** | 24 m |
| The Mansion | 19 | 8 | 50% | 12% | 18 m |
| His Nest | 13 | 12 | 42% | 0% | 29 m |

## What to change (ranked)
1. **Fix the dead zones: Last Gas and Hospital.** Add 3-4 tall pieces each (wrecked cars, ambulance, shed, fence run) in the open areas, so each has loops. Spec change + build_stop rebuild.
2. **Risk gradient for seeds.** Today seeds are spread at random. Put plain seeds within 20 m of the train and 1-2 **golden seeds** (worth 3) at the far end, next to where he starts. It ties into the greed choice.
3. **Hiding spots.** Bushes, barrels, wardrobes: crouch inside and he can't see you, but only if he wasn't chasing you. In code, a hide box list per stop, like Cover.
4. **A landmark per map**, seen from everywhere: farm windmill, gas sign, camp fire tower, carnival Ferris wheel, hospital chimney... Plus a light on the train (a lit lamp over the door) so the way home is always visible.
5. **Camp No-Sleep is too covered (63%).** It may be a maze where he gets stuck. Open one lane through the middle.
6. **Safe start.** No seed within 8 m of where you land; the first 4 s grace already exist.
7. **Light paths.** A few lamps along the main routes; dark corners hold seeds (risk).

## Hiding, measured (2026-12-17)
Before: no hiding places at all; the only "hiding" was crouching behind tall cover (dead-zone column above).
After (gen_stops.py picks them: back against tall cover, door facing out, spread out, never within 9 m of the landing):

| Map | spots | lockers | tables | map within 8 m of a hiding place | median seed -> hiding place |
|---|---|---|---|---|---|
| Foggy Farm | 6 | 3 | 3 | 67% | 7 m |
| Last Gas | 6 | 3 | 3 | 59% | 6 m |
| Camp No-Sleep | 6 | 2 | 4 | 57% | 9 m |
| Main Street | 6 | 3 | 3 | 61% | 7 m |
| Frozen Yard | 6 | 3 | 3 | 60% | 6 m |
| The Old Mine | 6 | 6 | 0 | 51% | 9 m |
| Graveyard | 6 | 3 | 3 | 54% | 7 m |
| Scrapyard | 6 | 6 | 0 | 56% | 5 m |
| Dead Carnival | 6 | 3 | 3 | 59% | 6 m |
| **The Hospital** | **4** | 3 | 1 | **36%** | **12 m** |
| The Mansion | 6 | 3 | 3 | 58% | 8 m |
| His Nest | 6 | 3 | 3 | 60% | 6 m |

The Hospital gets too few because it has almost no tall cover; fixing its dead zones (change #1 above) fixes this too.

## How hiding plays
- E near a locker or table: you get in (invisible, can't move, he can't see or hear you). E again: out.
- While he is within 16 m a bar fills; click inside the green last 35% to stay quiet. Too early or too late = a rattle.
  Bar time: Easy 1.5 s, Medium 1.2 s, Hard 0.9 s.
- A rattle sends him to your hiding place; if he gets there within 12 s he rips it open and you're caught.
- If he was chasing you and saw you get in, hiding fails: he goes straight to it.
- Searching, one time in three he walks up to a nearby hiding place and peers at it. If you keep quiet he walks on.
- If the train leaves while you hide, you missed it.

## Suspense, not open fields (zaiyh 2026-12-17: "there shouldn't just be open areas where you see everything")
Research (Resident Evil Requiem level team, Alien: Isolation team, Dead by Daylight maps, horror design theses):
1. **Hide what is ahead.** RE Requiem's team adds corners where real buildings would have none and puts partitions just ahead of the player so the threat stays hidden until you step past. Suspense = you know he is near but not where.
2. **Short sightlines.** Players fill unseen space with their imagination; a field where you see everything has no fear. Target: median sightline at eye height under 14 m (measured, see below).
3. **Never cornered.** Alien: Isolation's designers made sure the player is never trapped with no way out: loops, side rooms, second exits. Every yard in our maze has 2+ ways out.
4. **Off-centre doorways = blind corners.** A doorway in the middle of a wall lines up with the next one and gives a long view; we put each one at 20/35/65/80% along the wall so you can never see through two yards.
5. **Sound tells you he is near, sight doesn't.** Isolation's hiss and directional sound carry the fear (we already have the heartbeat + footsteps; keep them).
6. **Mix tight and open.** Isolation 2 adds open ground to its corridors for contrast: 30% of maze walls are left out, giving some bigger yards between the tight ones, and 11 m stays open in front of the train.

### How it's built (build_stop.py maze())
- The play area becomes a grid of 14 m yards. A depth-first maze is carved, then braided: 30% more walls removed and every dead end opened, so there are loops.
- Walls: each map's own solid piece (farm barn walls, cemetery crypt walls, mansion hedges, mine palisade, scrapyard fence...), 4.2 m tall so you can't see over.
- stoplib.sightlines() traces 8 directions from a 12 m grid at eye height (cap 40 m). Check fails if the median is over 14 m.

Sources: domusweb.it (RE Requiem architecture), pcgamer.com (making of Alien: Isolation), deadbydaylight.wiki.gg (maze tiles), gamedeveloper.com (horror level design: tension and chase).

## How other horror games build their maps (studied 2026-12-17, YouTube transcripts read in the browser)
**Lethal Company** ("How Lethal Company Mastered Multiplayer Horror", randomfireisbad):
- The interior is a branching tree of rooms and corridors that grows from the main entrance; branches merge into loops (modders resize tiles to one grid so branches can join).
- First junction: three doors, two of them decoys (bricked up, an empty office, a dead end). Hallways curve and branch: corners and choke points everywhere, you can't see into the next room until you're in it.
- Special rooms between the plain ones: small mazes, big open halls. No windows; only artificial light.
- First loot is near the entrance; the deeper you go, the easier you get lost and the further the walk back (risk by depth). Fire exits are a second, far-off way out.
- Random layout every visit, so nobody can memorise it; the group drifts apart because people move at different speeds, and alone is when the scares land.

**Resident Evil, Spencer Mansion** ("Art of the Level"):
- A hub with two mirrored wings, looping paths, shortcuts; one corridor is used 8 times in a perfect run. The playable area keeps widening and rarely cuts you off.
- Familiarity is the weapon: the second time through a known hallway, something changes (dogs through the window on the second pass, a broken door knob forces the long way round). The remake moved items and routes so veterans couldn't rely on memory.

**Roblox DOORS** ("Studying the Game Design of DOORS"):
- A random line of handmade rooms with gimmicks (levers, locks). Monsters only spawn when the room has somewhere to hide: random but never unfair.
- Fixed set pieces at the same rooms every run (room 50, room 100) between random ones. Lights flicker and noise rises before a monster arrives. A blind monster hunts by sound. A lit path during chases so the player isn't lost.

**Fortnite/UEFN horror** ("Designing Horror Islands w/ ItsBlind", UEFN build along):
- Cramped hallways with lots of cross-sections: a long hall with ten side openings says "it could come from any side".
- Light guides the eye: light the hallway, leave the corner dark so turning it feels nervous; keep the main hall bright, the side halls dark. Exponential height fog on the lights.
- Blackout events, more likely the longer a chase lasts; lights flicker near the player.
- Monster hearing: a medium radius (about 25 m) draws him over, loud noise starts a chase; a memory heat map so players camping in one corner get found.
- Sound pulls players into the dark (a ringing phone, a radio at the end of an unlit hall).
- Level streaming keeps several big environments from tanking performance.

### What this means for Beast Train
1. **Indoor maps: corridors + rooms, not a grid of equal rooms.** A main hall from the entrance, side corridors with many doorways, rooms off them, a few special rooms (big hall, mini maze, dead-end closets). Branches join back into loops; fire exits (side entrances) far from the main one.
2. **Decoy doors at the start**: the entrance junction offers three ways, one bricked, one a dead end.
3. **Risk by depth**: few seeds near the train/entrance, more and better ones deep inside (golden seeds at the far end).
4. **Lights**: main halls lit, side halls and corners dark; flicker near the beast; blackout chance rising with chase length (Verse).
5. **Replayability (our maps are built once, so the layout itself can't reshuffle)**: per run, Verse picks which doors are barricaded (props moved in/out), where seeds, bottles and hiding places go, and where the beast starts. Same building, different routes each run, the RE "door knob breaks" trick.
6. **Beast**: hearing radius that draws him to noise through walls, plus a memory of where players have been so campers get found (we have Search/Prowl; add the heat map).
7. **Fixed set pieces**: one scripted scare per map at the same spot every run (the Figure's room 50), between the random parts.
