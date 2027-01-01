# Rough cut: how to carry on (STOP 2)

One still per shot card, 91 in all. Five chats, one after another: s1-s18, s19-s37 and s38-s54 are done, s55 is next. Only zaiyh approves looks; only the main chat sends.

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

`--from` and `--to` are FRAMES, not shots (s1-s18 = 0 to 607, s19-s37 = 607 to 1337, s38-s54 = 1337 to 2112, s55 starts at 2112). Run the checks in the background, in parts, one after another.

## Files (`studio/`)
- `cast.luau`: everybody. Max slate blue and tall, Gus half his size in cream star pyjamas, Mom clear blue with a ponytail, neighbor, wife, dad and children, eight townspeople.
- `street_ref.luau`, `house_ref.luau`, `other_ref.luau`: the places. The layout is in the first lines of each. The house is one joined building: HALL, LIVING, STAIRS, KITCHEN, BEDROOM.
- `roughkit.luau`: the helpers in front of every rough file. `rough1.luau`: s1 to s18, one function for each shot.
- `World.luau`, `build_world.py`, `scenes.py`, `rough_stills.py`, `sync.py`: the machine.
- NOT adapted yet, still another video's copies, for the first clip: `acting.luau`, `Wear.luau`, `Faces.luau`, `Strong.luau`, `setkit.luau`, `take.py`, `poses.py`, `contact.py`, `feet.py`, `draft.py`.

- `bath_ref.luau`, `school_ref.luau` (corridor, sun through the right-hand windows), `lost_ref.luau` (porch at x 0, garden gate at x 60, one rose hue).
- `rough2.luau`: s19 to s37.

- `rough3.luau`: s38 to s54, the list among them.

## s55 and on
Write `studio/rough4.luau` (rough3's shape: `function S.s55() local f = begin("HOUSE") ... return function(t) ... shot("s55", t, {...}) end end`). It is picked up by itself. A set of its own needs a `<name>_ref.luau` and a line in `World.luau`, `scenes.py` and `build_world.py`.
Still to build: DREAM (s66). s42's dark place is made inside its own shot, on LOST's empty ground at x 29. BEDROOM and KITCHEN stand as simple rooms.
Ready to use in `roughkit.luau`: `badge(word, k)` with `onchest(r)` (orange name badge, MAX is drawn from strokes), `dogsit(k)`, `kneel`, `bow`, `portrait(hair, dress, bun, k)`, `paint(f, name, color)`, `day(f)` (the street in afternoon sun).
Local in `rough2.luau` and `rough3.luau`, copy them or move them to the kit:
- rough2: `dawn`, `morning`, `mombag`, `keys`, `pack`, `crowd`, `hoodup`, `dogbed`.
- rough3: `sheet(k)` = THE LIST, three folding panels (`L.set(cf of the middle, f1, f3)`, `L.head(cf of the heading, f, f3)`, `L.at(u, v)` a spot on it); `view(...)` = a lens looking at a flat thing, its top always up; `flapopen(c, flap, degrees)` = the badge's cover; `rose()` = the memory colour; `night()`; `alarm(h, m, k)` a clock; `peek(r)` = the mask with one corner lifted; `maxphoto(k)` = the picture of Max; the faces `down`, `understand`, `squeezed`.
- The turned photo frames and the soft gold of the bedroom are inside `S.s54`, the gold window inside `S.s53`: s55 on should use the same.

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
- A lens near somebody's shoulder ends up inside his head: put the paper to one side of him, and use the arm on that side.
- A frame is taller than a page is wide: to hide the lower names, fold the lower panels back (s41, s43).
- `lookAt` tilts a page seen from the side; `view()` in rough3 corrects it.
- An egg blanket near the lens turns into a big ball: use flat parts.
- In the rose colour everything is one hue: with `sat = -.75` a strong gold stays warm (s52).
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
- s24: repaired. Face, collar and watch clear, Gus behind her at the right with his head half behind her shoulder at the start. Her near arm is still large, low at the right.
- s25: his hand is at the edge of the badge, not flat on it, so that MAX stays readable.
- s32: the mug tips, but almost no milk shows.
- s33: his own arm covers the edge of the X.
- s34: repaired. A checked blanket tent tips over beside him and a bowl flies; part of it is cut by the left edge. The old fort is hidden for this shot.
- s35: Gus has his back to us. The wall lamp is moved 2.8 studs for this shot only.
- s36: the pan is hidden below the frame edge, steam is a few see-through eggs.
- s37: near stair posts hidden for this shot; Gus is seen mostly from behind and the side.

## s38 to s54: where they stand (2027-01-01)
`record.py --check-only` on frames 1337-1710 and 1710-2112, and again on 607-955 (s24) and 955-1337 (s34): size, flicker, camera, people and rigs all PASS.
Different from the card, or weak:
- s38: the near stair post crosses the board for the first moments.
- s39: the dog's ears do not fly; the crumbs are small blocks; the X of MAX touches the right edge.
- s40: his hand is only at the right edge.
- s41, s43: a big dark blue arm fills the bottom. In s43 the top of the heading is cut, the names are whole.
- s44: the lamp glows right above his head, a small bright spot on his chest.
- s46: seen from behind; the stair rail and its posts are hidden for this shot, the M of MAX is cut.
- s47: plays in the kitchen (the card says STAIRS, same house). The milk is a plain pale bar.
- s48: two stair posts frame Gus; the mask is small and partly behind his hand or a post.
- s49: Max walks toward the lens so that his face shows while the camera follows.
- s50: a chalk mark sits beside his mouth like a plaster.
- s51: the photo wall is not in view from left 30, so a portrait stands on the night table. The blanket is a flat plain slab.
- s52: small people, Max darker than Gus; colour nearly gone so that the gold door frame stays warm.
- s53: Gus is tiny in the gold window (8%), the other windows are lit pale mint. The drums stand on the next lawn and are cut at the right; the mailbox is moved.
- s54: the photo wall is moved about 2 studs for this shot; the blue of Max's jacket in the photo is only a strip.
