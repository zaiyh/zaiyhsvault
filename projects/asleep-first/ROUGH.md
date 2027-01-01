# Rough cut: how to carry on (STOP 2)

One still per shot card, 91 in all. Five chats, one after another: `briefs/rough_s1-s18.md` was the first. Only zaiyh approves looks; only the main chat sends.

## Open
- Our place: `studio/place/asleep-first.rbxlx` (not in git). Open only this one. `scaredy-cat.rbxlx` belongs to another chat: never change, save or close it.
- Every script finds our window by the name `asleep-first`. Only ONE connection at a time: never run two of these commands together.
- An empty place is no loss: `build_world.py` rebuilds all of it in about 3 seconds.

## Commands (from the vault folder, with `.venv\Scripts\python.exe`)
| Job | Command |
|---|---|
| Build | `projects/asleep-first/studio/build_world.py [CAST STREET HOUSE OTHER]` |
| Try shots | `projects/asleep-first/studio/rough_stills.py --test s19:.5 s20:.3` (shot : seconds in), pictures in `out/asleep-first/look/`, all in `_sheet.jpg` |
| Real stills | the same without `--test`, pictures in `out/asleep-first/rough_stills/` |
| Frame numbers | `projects/asleep-first/studio/scenes.py` |
| Checks | `projects/asleep-first/studio/sync.py scripts/roblox/record.py projects/asleep-first/studio/Shots.lua out/asleep-first/rough --from A --to B --check-only` |
| Save the place | `powershell -NoProfile -ExecutionPolicy Bypass -File projects\asleep-first\studio\save_place.ps1` |

`--from` and `--to` are FRAMES, not shots (s1-s18 = 0 to 607). Run the checks in the background, in parts, one after another.

## Files (`studio/`)
- `cast.luau`: everybody. Max slate blue and tall, Gus half his size in cream star pyjamas, Mom clear blue with a ponytail, neighbor, wife, dad and children, eight townspeople.
- `street_ref.luau`, `house_ref.luau`, `other_ref.luau`: the places. The layout is in the first lines of each. The house is one joined building: HALL, LIVING, STAIRS, KITCHEN, BEDROOM.
- `roughkit.luau`: the helpers in front of every rough file. `rough1.luau`: s1 to s18, one function for each shot.
- `World.luau`, `build_world.py`, `scenes.py`, `rough_stills.py`, `sync.py`: the machine.
- NOT adapted yet, still another video's copies, for the first clip: `acting.luau`, `Wear.luau`, `Faces.luau`, `Strong.luau`, `setkit.luau`, `take.py`, `poses.py`, `contact.py`, `feet.py`, `draft.py`.

## s19 and on
Write `studio/rough2.luau` (rough1's shape: `function S.s19() local f = begin("HOUSE") ... return function(t) ... shot("s19", t, {...}) end end`). It is picked up by itself. A set of its own needs a `<name>_ref.luau` and a line in `World.luau` and `scenes.py`.
Still to build: BATH, SCHOOL, LOST (street at night, porch, gate), DREAM. BEDROOM and KITCHEN stand as simple rooms.

## Facts that cost time
- Yaw: 0 looks to -z, 90 to -x, 180 to +z, 270 to +x. Lens angle: the side the person faces (+z 0, +x 90, -z 180, -x 270), plus the card's "right", minus its "left".
- Head left is plus. Turn faces 20 to 35 degrees to the lens on side-on shots, or only hair shows.
- `v` in `shot()` is the height of a 5.4-stud grown-up. Gus is .52 of that: he measures about half of what the card size says, and a full shot of him is about 45% at most.
- The size check counts only people whose feet are in the picture. A child cut at the waist is not measured, so look at it.
- Light turns cream and pale skin white fast: brightness about .8 on Gus and the neighbor.
- Hide walls in front of the lens with `away(f, "NearWall")`. Names: NearWall, Ceil, BedCeil, BedWall, BedNear, BedRight, KitNear, KitLeft, HallRight, HallNear.
- Near arms hide faces: for a close shot let the far arm do the touching.
- `record.py` on a range under 9 frames takes pictures of ALL 607 frames (4.5 minutes). Use 0-258 and 258-607: 65 and 80 seconds.
- Sitting and lying people get `QA_Air` from `sit()` and `lie()`; without it the feet check calls them floating.

## s1 to s18: where they stand (2027-01-01)
Camera, people, rigs and flicker: PASS on frames 0-607. Size: FAIL on s5, s14 and s15, and on those only.
**Why the size fails:** `scripts/roblox/shot_mix.luau` measures everybody as a grown-up. Measured by their own height: s5 Girl 92%, s14 Gus 91%, s15 Gus 78%. The card says M. It comes back in every medium shot of Gus until the ruler uses the person's scale. Shared script, not changed here. Do not pull the lens back to please it.

Different from the card, or weak:
- s2: the camera check could not read the move (too dark), so nobody has checked it. The dad's own legs are under the blanket. Also hard to read, by the same check: s5, s10.
- s1: the people in the windows are small (9-14%); the push is partly a zoom of the lens.
- s9: Gus is seen from behind.
- s11: the lamp covers the X of MAX.
- s12: his hand is about half a stud under the stroke.
- s16: lens at right 22 instead of left 35: from the card's side the door frame covered his face. The dog is mostly hidden.
- s18: the coat rack is not in the picture, so "waves at the coat rack" reads only as waving the wrong way. Black gap above the stairs, also in s16.
