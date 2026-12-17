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
