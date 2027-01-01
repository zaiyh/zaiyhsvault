# Rough cut: how to carry on (STOP 2)

One still per shot card, 91 in all. Five chats, one after another: s1-s18 and s19-s37 are done, s38 is next. Only zaiyh approves looks; only the main chat sends.

## Open
- Our place: `studio/place/asleep-first.rbxlx` (not in git). Open only this one. `scaredy-cat.rbxlx` belongs to another chat: never change, save or close it.
- Every script finds our window by the name `asleep-first`. Only ONE connection at a time: never run two of these commands together.
- An empty place is no loss: `build_world.py` rebuilds all of it in about 3 seconds.

## Commands (from the vault folder, with `.venv\Scripts\python.exe`)
| Job | Command |
|---|---|
| Build | `projects/asleep-first/studio/build_world.py [CAST STREET HOUSE OTHER BATH SCHOOL LOST]` |
| Try shots | `projects/asleep-first/studio/rough_stills.py --test s19:.5 s20:.3` (shot : seconds in), pictures in `out/asleep-first/look/`, all in `_sheet.jpg` |
| Real stills | the same without `--test`, pictures in `out/asleep-first/rough_stills/` |
| Frame numbers | `projects/asleep-first/studio/scenes.py` |
| Checks | `projects/asleep-first/studio/sync.py scripts/roblox/record.py projects/asleep-first/studio/Shots.lua out/asleep-first/rough --from A --to B --check-only` |
| Save the place | `powershell -NoProfile -ExecutionPolicy Bypass -File projects\asleep-first\studio\save_place.ps1` |

`--from` and `--to` are FRAMES, not shots (s1-s18 = 0 to 607, s19-s37 = 607 to 1337, s38 starts at 1337). Run the checks in the background, in parts, one after another.

## Files (`studio/`)
- `cast.luau`: everybody. Max slate blue and tall, Gus half his size in cream star pyjamas, Mom clear blue with a ponytail, neighbor, wife, dad and children, eight townspeople.
- `street_ref.luau`, `house_ref.luau`, `other_ref.luau`: the places. The layout is in the first lines of each. The house is one joined building: HALL, LIVING, STAIRS, KITCHEN, BEDROOM.
- `roughkit.luau`: the helpers in front of every rough file. `rough1.luau`: s1 to s18, one function for each shot.
- `World.luau`, `build_world.py`, `scenes.py`, `rough_stills.py`, `sync.py`: the machine.
- NOT adapted yet, still another video's copies, for the first clip: `acting.luau`, `Wear.luau`, `Faces.luau`, `Strong.luau`, `setkit.luau`, `take.py`, `poses.py`, `contact.py`, `feet.py`, `draft.py`.

- `bath_ref.luau`, `school_ref.luau` (corridor, sun through the right-hand windows), `lost_ref.luau` (porch at x 0, garden gate at x 60, one rose hue).
- `rough2.luau`: s19 to s37.

## s38 and on
Write `studio/rough3.luau` (rough2's shape: `function S.s38() local f = begin("HOUSE") ... return function(t) ... shot("s38", t, {...}) end end`). It is picked up by itself. A set of its own needs a `<name>_ref.luau` and a line in `World.luau`, `scenes.py` and `build_world.py`.
Still to build: DREAM, and the dark front door of s42 in LOST. BEDROOM and KITCHEN stand as simple rooms.
In `roughkit.luau`, ready to use: `badge(word, k)` with `onchest(r)` (orange name badge, MAX is drawn from strokes), `dogsit(k)`, `kneel`, `bow`, `portrait(hair, dress, bun, k)`, `paint(f, name, color)`, `day(f)` (the street in afternoon sun). Helpers inside `rough2.luau` (`dawn`, `morning`, `mombag`, `keys`, `pack`, `crowd`, `hoodup`) are local there: copy them or move them to the kit.

## Facts that cost time
- Yaw: 0 looks to -z, 90 to -x, 180 to +z, 270 to +x. Lens angle: the side the person faces (+z 0, +x 90, -z 180, -x 270), plus the card's "right", minus its "left".
- Head left is plus. Turn faces 20 to 35 degrees to the lens on side-on shots, or only hair shows.
- `v` in `shot()` is the height of a 5.4-stud grown-up; Gus is .52 of that, so multiply. The size ruler measures each person by their OWN height (changed 2027-01-01): a size FAIL on Gus or a child is real, so move the lens back. W is under 30% for EVERYBODY in the picture with head and feet in it, extras too.
- The size check counts only people whose feet are in the picture. A child cut at the waist is not measured, so look at it.
- Light turns cream and pale skin white fast: brightness about .8 on Gus and the neighbor.
- Hide walls in front of the lens with `away(f, "NearWall")`. Names: NearWall, Ceil, BedCeil, BedWall, BedNear, BedRight, KitNear, KitLeft, HallRight, HallNear, StairNear (closes the stairwell; hide it when the lens looks in from the living room).
- An arc also needs `c0` to `c1` to slide the same way as the lens (arc L: x falls, arc R: x rises, when the lens looks to -z); turning only `a0` to `a1` measures under 3% and fails.
- Text on a part stops growing at 100 px: draw big words from strokes, as `badge` does.
- Near arms hide faces: for a close shot let the far arm do the touching.
- `record.py` on a range under 9 frames takes pictures of ALL 607 frames (4.5 minutes). Use 0-258 and 258-607: 65 and 80 seconds.
- Sitting and lying people get `QA_Air` from `sit()` and `lie()`; without it the feet check calls them floating.

## s1 to s37: where they stand (2027-01-01)
`record.py --check-only` on frames 0-258, 258-607, 607-955 and 955-1337: size, flicker, camera, people and rigs all PASS. The share of wides and close-ups is judged only on the whole video.
Different from the card, or weak:
- s2, s5, s22: the camera check calls them hard to read. s2 reads nothing at all (too dark), so its move is unchecked.
- s1: the faces are bigger (18-28%), the neighbor in the deck chair is the clearest one. The lamp post is hidden for this shot and the mailbox moved.
- s9: Gus is seen from behind.
- s11: lamp clear of MAX; Max's hair touches the foot of the A.
- s12: the chalk is drawn long so that it reaches the stroke; the hand itself is under it.
- s16: lens at right 22 instead of left 35. The dog is mostly hidden.
- s18: the coat rack is now in the picture, its coat is large and dark at the right edge.
- s19, s23, s26, s37: small faces, as wide shots are. s23 has Gus from the side, bent over.
- s24: Mom's near arm is a big block across her chest; Gus is only a head behind her.
- s25: his hand is at the edge of the badge, not flat on it, so that MAX stays readable.
- s32: the mug tips, but almost no milk shows.
- s33: his own arm covers the edge of the X.
- s34: the blanket fort coming down shows only as a piece of cloth at the left edge.
- s35: Gus has his back to us. The wall lamp is moved 2.8 studs for this shot only.
- s36: the pan is hidden below the frame edge, steam is a few see-through eggs.
- s37: near stair posts hidden for this shot; Gus is seen mostly from behind and the side.
