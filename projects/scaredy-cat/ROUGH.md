# Scaredy-Cat: how the rough stills are made (from the chat that made s1-s40, 2026-12-31)

# Rough cut part 2 (s19-s40): for whoever does s41 on

1. **Every `function S.sN()` needs a literal `begin("SET")` on its own line.** `scenes.film()` reads it with a regex; without it sync.py crashes and no check runs.
   Shared staging takes the folder: `local p = party(begin("HOME"))`.
2. **Checkered props:** props with only `_parts` files (ca_cake, red_bike) fail in `push_props.py`; push them with `push_glb.py <parts.glb> <parts.json> <name> TownKit`.
   Pushed so far: all HOME `lr_*`, ca_cake, red_bike, real_bush, real_oak_far, real_pine_far. HOME, SCHOOL, GOLD, ZOO rebuilt. Counting "empty meshes" misses TownKit props: look at a still.
   The place is saved, but meshes made in the session can come back empty after a restart: look at one still per set first.
3. **Ground heights:** school yard .06; bridge bank .8 from z 121; sleepers 0 up to z 117; HOME telly at z 9.4 (hide it with `away`), room ends about z 13.
4. **Wide = person under 30% of the height** or shot_mix fails it. Two people closer than about 2.4 studs fail overlap_check.
5. **Cape:** `Wr.cape(rig, colour, length)`; `cp(t, { lay = function(x, v) return worldPos end })` lays the cloth by hand (the blanket in s13).
6. **Checks on part of the film:** `record.py ... --from A --to B --check-only` (s1 0, s19 793, s40 ends 1778). Whole shots only. Moon Animator's window hidden first.
7. SCHOOL brick: school_ref.luau's recolour line sat behind a comment and never ran; it does now (grey-beige, was dark red).

# Rough cut part 3 (s41-s62) and the light fix for s1-s40

8. **Where:** `rough.luau` under "PART 3"; s53 stays in `past.luau`. s63-s84 belong to `rough3.luau` (another chat).
9. **New set LANE** = the street at night (`build_world.py LANE`, from the vault root: from `studio/` it cannot find `push`). STREET and LANE share one file and one street sign, "MILL LANE" (a made-up name: nothing in the script gives one).
10. **Light lives in the set file:** GOLD and SCHOOL now have the sun at the lens side (latitude 88 and 66: a high latitude puts the noon sun toward +z). `begin()` puts the whole set light back, so a shot may change `game.Lighting` for itself (`bright(.3)`, s40's own low sun).
11. **NIGHT has a train standing ready with its lamp on (z -24).** Its beam burns anyone on the bridge white. Shots without the train call `notrain(f)`.
12. **A mesh counts as its box in overlap_check.** The bed's frame was one mesh, so everybody in it "failed". `"_split": true` in the prop's `_rbx.json` pushes it as loose pieces; done for lr_bed. Push props again before building a set after a restart.
13. **Camera check:** a slide, arc, rise or drop only counts when the aim point travels with the lens (measured side or up of about 3 or more). Moving the lens round a fixed aim measures as turn.
14. **SurfaceGui and thin plates:** a sign must stand on the lens side of its pole or the pole crosses the letters.
15. **After a restart:** push `lr_bed, lr_window_small, lr_curtain` into TownKit, then build BEDROOM HERS PAST NIGHT GOLD SCHOOL STREET LANE.

# Rough cut part 4 (s63-s84): the bridge at night

16. **Where:** `rough3.luau`; s73, s74, s76, s78 are in `night.luau`. In one `rough_stills.py` run, group the shots by file: going back to an earlier scene file errors.
17. **Every NIGHT shot calls `train()`**, also when no train is seen: it drives the parked train away. `tr(z, side, k)`: k is the light. Over about 1 the light burns skin white; .05-.1 when it shines straight at a face (s79).
18. **Frozen Wren is one pose everywhere:** `frozen(x, z, yaw)` = mittens 1.3, pose, plant, then `Wr.frost(w, 1)` LAST (frost covers the pose it finds).
19. **The bag:** in her teeth s73-s75, falls at .95 s in s75, lies on the deck at her feet from then on: `bagat(her x)`. It must still lie there in s85-s98.
20. **The cape:** on him to s75, on her from s76. He has no cape after that.
21. **An arm that ends short:** `grab(r, "RA", point)` slides the shoulder up to .34 stud (s75, s76, s77).
22. **Two people in one M shot do not fit** 9:16 when they stand side by side: put the smaller one a stud nearer the lens and turned to it (s77).
23. **A half-hidden blue light turns frost white:** keep moon lights on her under about 1.2 (s72 was burnt at 3).
24. **Moon Animator's window** is a ScreenGui: `CoreGui.MoonAnimator2Gui.MoonAnimator.Enabled = false`, and true again after.
25. **Behind the lens counts too:** the ZOO path bushes (z -23) swallow a lens at z -21: `away(begin("ZOO"), "real_bush")`. In LANE the bus stands round z -10: a runner coming at us must stop before about z 15 (s66).
26. **An arc round a fixed aim is on the limit** (s68 read 3.7 %, then 2 % on the same camera). Let the aim travel half a stud the same way: 19.6 %.
27. **The word "pull" on a card is read as a pull-back**, also in "slide L with each pull" (s75): it got a small real one.
28. **A light behind the cape washes it pink:** .35 at 13 studs, not 1.6 (s70).
29. **Where:** s85-s106 in `rough4.luau`; s90, s91, s92, s94 in `night.luau`.
30. **The cape from the front is a thin red edge or nothing.** `flag(cp, t, rig, direction, length, height)` (`rough4.luau`, `night.luau`) streams it sideways with its width upright. Send it away from the other person.
31. **A mitten is several parts with their own welds.** Throw it as one piece: new weld = arm:Inverse() * group * middle:Inverse() * old weld. Moving each part to one point crushes it into a lump (s103).
32. **Two people hugging from behind hides both faces.** Side-on, his head turned about 50 to the lens, shows her face, his eyes and her mitten (s93).
33. **The white ball in the gap (s90):** 7.6 wide at the train's front, behind the two heads, so it rims both faces.
34. **s102's tag says WREN + ME:** the brother has no name in the script. Not decided by zaiyh.
35. **Checks start through `sync.py scripts/roblox/record.py ...`**, never `record.py` alone: alone it looks for another Studio and says "not connected", and no check runs.
36. **The line is one path, `W.rail(s)`** (`World.luau`): straight from s -124 to 140, bends left to the lit halt (s 228) and right into the tunnel (s -189). Sleepers, ballast, halt and train all sit on it.
37. **The train is placed only with `W.train(m, z)`** (or `train()` in the scene files, `tr(z, _, light)`): z is its front, every carriage follows the bend, no z puts it out of the world. No loose lamp ball: only s90 and s91 have one. s71 shows only the light on the rail, because the train first comes round the bend in s78.
38. **The set needs the meshes `stone_a`, `stone_b`, `stone_c`** (`library/props/make_stones.py`). After a Studio restart without a saved place, push them again before `build_world.py`.
39. **The steam at the cylinders is ParticleEmitters.** A frame-by-frame recording has to emit them by hand (`library` notes on particles in `workflow/engine.md`).
40. **The low moon is cropped at the left edge of s97 and s98:** it is moved away in those two shots.
41. **The animals are pushed data:** `lion shark bird fish wasp dog_bits frost_hand sea_top zoo_bits` (`library/props/<name>/<name>.json`, `push.py scaredy-cat <name> <json>`). After a restart push them again, then `build_world.py SEA ZOO`.
42. **The bulldog's own mesh is locked** (a store model: Studio answers "no permission to load asset"). `store(DOG, ...)` dresses it by itself with `Wr.dog`: wet nose, glint, nose fold, tag; a fourth argument `true` adds drool. Fur grain and brindle are not possible without its mesh.
43. **The boy asleep on the lion:** `R.at(b, Wr.onLion(o, k))` and `cp(t, { lay = Wr.lionCape(o, side, k, kick) })`, side 1 toward the pen (s13), -1 toward the path (s64). The cape follows the lion's real height; the mane is a stud higher than the back, so he is pitched, never level.
44. **The sea is one painted sheet, `sea_top`,** and the shot lets it drift: borrow the parts whose name starts with it, move them a little with t (s12, s63).
45. **`burst()` throws clear blue shards** in every shot that uses it (s4, s55, s92, s93, s97, s101). `papers(n, seed, col, true)` puts stamps and lines on the letters (s2, s3).
46. **Tried and taken out:** icicles under Mr. Pell's sleeve in s7 (two tries): grains of rice at phone size.
47. **Two bodies are put together by measuring, never by a guessed distance:** `Wr.touch(r, { { other's part, r's part } }, dir, g)` in `Wear.luau`. Hits: `Wr.bonk(t, T, run, back)` gives the air between the heads, `heads()` (`night.luau`), `brow()` (`rough4.luau`) and `act_headbutt.luau` use it.
48. **Check it over the whole move:** `contact.py <tag> s24 s91 ...` (about 10 s a shot) prints the deepest overlap and the frame. It does not see mitten in mitten, hair in hair, or anybody in the set.
49. **What looked like heads inside each other was the far arms** (up to .86 studs). Turn the bodies only a third of the way to the lens and let the neck do the rest, arms a little back.
50. **The carry is one function, `Wr.under(w, b, t, pitch, fw)`** (s94-s97): he lies against her side, her arm and mitten over his back. `Wr.wrist` bends a mitten at the wrist.
51. **s93 is a pat on the back from behind, not the hug** (its card says a mitten landing on his back). s76: he stands on the school bag, as in s90, or his arms cross his own face.
52. **Left as it was:** s13, the mane reaches .31 into his jumper and reads as fur around him. Fringes still go up to .24 into the other forehead at a hit; `Wr.press` can shorten a fringe, not tried.

## New angles, batch 1 (2026-12-31): s2 to s58, 24 shots
53. **A low lens saw the top edge of the painted sky.** `sky.luau` now has a `SkyLid` just inside the four sky walls, in the top colour. Never level with the wall tops: that is a new flicker fault.
54. **`record.py --from/--to` are frame numbers, not shot numbers.** Given shot numbers it measured the whole video for ten minutes. If it is killed, its video capture and the tall window stay on: run `studio_vrec.plugin(s, False)` and `studio_vrec.RESTORE`, and delete the clip it wrote.
55. **`contact.py` signs differ by column.** heads and body: plus = apart. mitten, hair and own: plus = inside.
56. **A lens over a shoulder:** both her arms go back, or the near sleeve hides his face (s27). Start the arc where his face is clear.
57. **Wides measure closer than they look.** From high up or low down a person still fills over 30%: open the lens to 63-78 instead of walking back through a wall (s21, s25, s31).
57b. **Hide the Moon Animator window before `record.py`:** over the viewport it dims the marker flash and the check stops with `list index out of range`.
58. **Ready to reuse:** `cuff` (frost out of wool), `rime` (frozen feet), `plaid`, `hallfill` (hall dressing), `laneend` (the near end of the street). The cat on the wall is the generated mesh `Store.cat`, asset 109386745095140; it lives in the place file.
59. **Left as it was:** s20, a laughing kid's leg sits .03-.06 deep in the sofa cushion and a mitten .32 in the next kid's sleeve. s53, her own arm .25 in her head as she lifts the cape off. s10, gran's arm .13 in her own head. s31 pushes at 5%/s, slow when judged alone.
60. **Second pass on four (14:34):** s2 letters burst behind the dog, so his face stays clear. s11 is wider, with both inside the frame and a gap between them. s29 turns his back to the lens and the cape blows out. s31 has two seated and two standing kids beside the lens.
61. **`shot_mix` counts anyone whose middle is inside the frame**, so a near back must sit with its middle past the edge or a wide reads as a full (s31 .61, then .29).
62. **Left in s31:** the middle of the floor is still bare, and the push is 16% at 5%/s: `camera_move` fails when it is judged alone.

## New angles, batch 2 (2026-12-31): s60 to s103, 23 shots
63. **Which version won.** Two lenses tried per shot beside the old still. Card's lens: s62 s79 s84 s89 s91 s94 s101. The other one: s66 s67 s69 s75 s77 s82 s92 s93 s98 s103. s60 s80 s85b s100 keep their lens, only the Fix. The old lens is back in s61 and s83 (note 71).
64. **Off the card, with the reason.** s75 stays inside the bridge, low over the rail: from outside, the handrail cut across both bodies. s93 is a soft pat seen from the front: over her shoulder her mitten hid him. s103 is over the bin, not from inside it: the bin's mouth read as a black window frame. s69 is turned a quarter, so the row runs down the tall picture.
65. **A big mitten between the lens and a face hides the whole person** (s92, s93, s103). Put the lens on the far side of the mitten, or drop that arm once the hit is over.
66. **s75: his hands go either side of her arm** (reach to 1.03 studs in front and behind it). His arm was .78 deep in hers for the two heaves; now it only reaches .42, for a moment, as he sinks. The sinking pose is the old one: moved back or turned, his legs land in the rail.
67. **Less stepping back brings contact back.** s92: she stayed closer to keep him in frame, and the mitten went .36 into his arm. A quick step back (.2 to .36 s) and a small return keeps it clear.
68. **A lens straight down has no "drop" for `camera_move`:** going down reads as a push. s69 also slides along the row.
69. **Ready to reuse in `acting.luau`:** `walltop` (cat on the wall), `stopsign`, `nightend` (lit lane end with a shop and bike), `sparks`, and `village(s)` in `rough3.luau` (far lights by the river).
70. **Weak in batch 2:** s100, the kids are small and at the edges. s77, we see her, not his face. s82, his face is under his hair. s98, the gap under the sleepers is still dark. Contact left: s75 her mitten .57 in his head as he sinks (as before), s77 .24 arm and .19 mitten. s66, s67, s93 and s100 move at 3.9 to 4.8%/s, slow when judged alone.
71. **Four corrections (15:47), sheet `angles-2-5.jpg`:** s61 and s83 have the old lens back. At paving level the moon sat on his head and the sky was empty; at rail height the kids stood in front of the train and made it small. s83 keeps the sparks. s101: the swat comes down beside him and the whole laugh stays clear. s98: moonlight on the sleepers and cross beams; the dark that is left is the drop below the bridge, a lamp up here does not reach it.
72. **A big thing gets small when people stand between it and the lens.** For scale keep them low in the frame, with clear space around the big thing.
