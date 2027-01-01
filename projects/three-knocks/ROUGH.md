# Three Knocks, rough cut: how the shots are made

All 71 shots are made. Record check over the whole film (0 to 3078, 2026-12-31, after the 12 moves): sizes, flicker, overlaps and people pass; the camera check failed on s13 alone, fixed in the round after the cast (s11 s13 s15 s30 s48 s51, see the last traps). The shots: s1 to s18 in `studio/rough1.luau`, s19 to s37 in `rough2.luau`, s38 to s54 in `rough3.luau`, s55 to s71 in `rough4.luau`. After zaiyh saw the rough cut, 12 shots moved to other places and are made new in `rough5.luau` (s4 s7 s12 s15 s16 s17 s18 s25 s26 s30 s47 s48); their old versions are out of `rough1` to `rough3`. The film is frames 0 to 3078. Next: the main chat makes the rough cut video. Each file is picked up by itself. Frame numbers of every shot: `.venv\Scripts\python.exe projects/three-knocks/studio/scenes.py`.

## Open the place
Only one chat at a time in our Studio. The place is `studio/place/three-knocks.rbxlx` (on this computer only, git does not carry it). Is it open? `find("three-knocks")` in `library/mesh/push.py` answers. If not, start the **newest** installed Studio with it, the older one stops at "out of date, reinstall" (do not press that; nothing has to be installed):
`& "$env:LOCALAPPDATA\Roblox\Versions\version-0f7d2691d8c34f57\RobloxStudioBeta.exe" "D:\zaiyhsvault\projects\three-knocks\studio\place\three-knocks.rbxlx"`
`pie` and `three-words` may be open beside it. Their real content is only in those windows: never close, save or change them.
Place lost or empty: `build_world.py` makes all of it again from the files in 7 seconds.

## Make, look, check
| Step | Command (from D:/zaiyhsvault, `.venv\Scripts\python.exe` first) | Time |
|---|---|---|
| cast and sets, after a change | `projects/three-knocks/studio/build_world.py [CAST HOME PORCH ROOMS CLASS PARK SHOP PHOTO OTHER]` | 7 s |
| try pictures at any second of a shot | `projects/three-knocks/studio/rough_stills.py --test s19:.1 s19:1.2` → `out/three-knocks/look/` | 2 s each |
| the real still | the same without `--test` → `out/three-knocks/rough_stills/s19.jpg` | 2 s each |
| the vault's checks | `projects/three-knocks/studio/sync.py scripts/roblox/record.py projects/three-knocks/studio/Shots.lua out/three-knocks/rough --from A --to B --check-only` | 2-3 min for 18 shots, run it in the background |
| save the place | `powershell -NoProfile -ExecutionPolicy Bypass -File projects\three-knocks\studio\save_place.ps1` (it presses Ctrl+S only when our window is really in front, then prints the file's size, about 88 MB) | 5 s |

`rough_stills.py` prints each person's size: % of the frame's height, and in brackets the number the check uses (W under .30, F .30 to .85, M .85 to 1.0, C over 1.0, taken at the middle frame of the nearest person in view). Children are small (.62 to .9 of a grown-up), so a child at F .80 fills only 55-60%.
Never start `record.py` alone: `sync.py` gives it our window and the newest files.

## A shot
```lua
function S.s19() local f = begin("ROOMS") local h = who("Brother", "sad")   -- once: set, people, props, lamps
	return function(t) at(h, x, z, yaw) arms(h, 10) head(h, up, left)       -- every frame, from t alone
		shot("s19", t, { c0 = V(..), c1 = V(..), a0 = 10, a1 = -6, v0 = .28, v1 = .31, h0 = 1, h1 = 1 }) end end
```
`begin("SET")` must stand there as plain text and be the set on the card. The helpers and what they take are described in one line each in `studio/acting.luau`. New since s19: `crawl` (hands and knees on the floor), `kneel`, `clasp` (the copy's hands together), `bagp`, `trashcan`, `drips`, `puddle`, `wisps` (cold breath). `crushed` (the crown after the storm: flat, bent, wet), `face` (change a face during a shot), `hop` (a pea jumping), `dusk(f, .7)` (the whole room darker, .4 at s43 to .85 at s52), `bedlamp`. In `rough2.luau`, to copy when needed: `dry` (rain with a dry ring round the copy), `tree`. In `rough3.luau`, to copy when needed: `HIT1` `HIT2` `HER3` (seconds of the knocks), `rap` (a knuckle on wood), `huddle` + `wrap` (the real June sitting in the doormat), `lampoff` (porch lamp out), `doorline` (the light under the door), `nights` (the two bedrooms), `fall` (his chair on the floor). In `rough4.luau`: `swayb` (the bag hanging from an arm end), `mat` (the doormat flying), `pair` (the two of them face to face, s56 to s58). In `rough5.luau`: `grab` (parts of the set in groups by name, to move them: the boxes, a swing), `sun` and `gold` (time of day in PARK), `skycard` (a painted evening sky behind everything, square to the lens), `cart` (the shopping cart), `cape`. Most used: `at` `sit` `lie` `reach` `arms` `legs` `head` `fist`, `door(f)` → `(open, jump, flap)`, `hanging(f)` (the lamp), `away(f, "Name")` hides a part of the set for one shot, `gloom(.28)` makes the hall behind the table dark, `amber()` for a memory, `crown` + `wear`, `mud`, `cape`, `rain`, `lamp`, `supper` + `hold`.
**Camera, `shot`:** `c` is the point looked at, `a` the side the lens stands on (0 = +z, plus = further right), `v` the size (see above), `p` the tilt in degrees exactly as on the card (plus looks UP, minus looks DOWN; the lens goes that much lower or higher), or `h` the lens height over the point. `tilt` rolls the picture for the whole shot. Push = `v1` bigger (12% push: `v1 = 1.12 * v0`). Slide = move `c` sideways. Arc = change `a`. Rise = change `c.Y` and `h`. `dolly` takes plain points instead.
**From card to lens:** `a` = the way the person faces + the card's side (right plus, left minus). Facing +z (from the table to us) base 0; facing the door base 180: "right 35" = 215; facing +x base 90. Lens position = c + distance x (sin a, cos a), distance = 5.4 / (2 tan(fov/2)) / v. The hall is narrow: a bigger `fov` (65 to 80) brings the lens inside the walls at the same size.
Directions: x right, y up, z toward the lens in HOME, PORCH, ROOMS and CLASS. Yaw 180 looks at +z, 0 at -z, 90 at -x, 270 at +x.

## Acted in the new way: s1 to s10 (2026-12-31)
`studio/rough6.luau` holds the acted s1 to s10. It loads after `rough1` and `rough5`, so it wins over the old versions there, which stay for comparing. Plan and reference moments: `movement.md`. Cameras, sizes, order, sets, cast and knock times are the old ones.
- **Tools** in `studio/acting.luau`: `flow` (a value that goes to marks, with a small dip before and a small overshoot after), `plant` (shoes stay on footprints, hips move over them), `tread`, `stance` (a turned stand with one shoe ahead), `hair` (one piece, lags behind the head). At the top of `rough6`: `aim` (the arm angles that hit a point, so a hand can swing to it), `ring` (what shakes on after a knock), `chain`, `gaze` (slides the drawn eyes; more than about 11 degrees puts them in the hair, more than 5 down puts them on the mouth).
- **Look at it:** `studio/strip.py s4 --frames 0,3,6,12 --old --feet --ref hexed:149.83:1` puts Old Souls, the old version and the new one in three rows and prints how far each shoe slides. About 2 s a picture. Sheets: `out/three-knocks/motion/<shot>_before_after.jpg` (this computer only).
- **Bare set for the flicker fix:** put the borrowed parts home first, otherwise the next shot undoes the fix.
- s1: the window upstairs now really goes dark at .60. The card always asked for it, but the code only moved the pane, not the lamps behind it.
- **Camera check is noisy on s7:** the same camera measured 4.1, 3.0 and 0.1% sideways. s2 and s7 got a last look-at point .25 and .2 stud further along; nothing else in any camera changed. Measure one shot alone: run `record.measure` through `sync.py` (45 s for two shots).
- Shrink a strip to thumbnail size: what is not clear there is too small (main chat, 2026-12-31).
- Arms in front of a face come from `reach` at chest height with a high lens: keep hands under y 3.9 (s8, s10).

## Supper and the backstory acted: s11 to s24 (2027-01-01)
`studio/rough8.luau` wins over `rough1`, `rough2` and `rough5`. Plan and **every knock, crash and door time for the sound**: `movement.md`, third part; the same numbers stand in `T8` at the top of the file.
- **Tools:** `shade8` (the shadow in s12: 44 thin locks over 26 short thick ones, each with its own swing), `strip8` (the crown as a flat strip that bends into the very ring of `crown()`), `spray` (drops or crumbs thrown from a point), `crawl8` (arms that give way while the hands stay on the ground), `liehip` (sit up from lying, hips stay), `cape8` (40 rows, no stairs).
- **Faces not in the cast's list** can be put together at the top of a scene file from eyes and mouths that are: `F.SETS.pain = { F.SETS.strain[1], F.SETS.fear[2] }`. `F.set` draws them the first time. A name that is nowhere stops the shot with "no face called".
- **Thrown boxes (s15):** each box tries 60 throws and keeps the one that stays out of the line from the lens to both faces.
- **Cloth turns white** when a lamp beside the lens meets a chest that faces it (s11, s21): move the lamp to the other side or turn the chest, do not darken the lamp.
- **Before Studio:** look whether `out/three-knocks/studio_ready.txt` is still there, before every run and not only the first. Two chats in one window break each other's pictures.

## Perfect June and the wet crown acted: s25 to s42 without s34 (2027-01-01)
`studio/rough9.luau` wins over `rough2`, `rough3` and `rough5`. Plan and **every sound time**: `movement.md`, last part; the same numbers stand in `T9` at the top of the file.
- **Two ways of moving:** the copy starts and stops dead (`flow` with no bounce), never blinks; he and real June overshoot, settle and breathe.
- **Tools:** `wet9` (the sprung-open crown of s34, upright), `pour9` (water off it, then drips), `kneel9`, `liehip`, `march9` (tiny even steps), `cloud9` (soft breath), `pool9` (wet stain on the floor), `gaze` (eyes only), `aim9`, `within` (mouth open now).
- **Soft smoke or breath that is the same in every take:** a `Beam` as wide as it is long with `smoke_main.dds` on it, `LightInfluence` 0. Plain beams (`wisps`) have straight edges and read as glass when they are bright. Particles cannot be posed by time.
- **A stain of several round pieces:** draw them as frames in one `CanvasGroup` on one see-through plate. Parts on top of each other flicker or show as plates.
- **A warm lamp eats a blue floor:** darker paint on the ground did not help in s60b, Neon went black or poster blue. Find the lamp that reaches the ground (`PorchLight`, range 18) and shorten it for the shot.
- **A hand that must touch a wall behind the head:** lift it to the height of the shoulder first. Low across the bed the arm is used up before the wall.
- A lid, a box or a crown goes to the side or below the face from frame 0, not through it.
- Under 1.2 GB of free memory: our window was restarted once, process 4448. `build_world.py`, then `zfight_fix.py` on HOME, ROOMS, SHOP, PHOTO and PORCH. CLASS, PARK and OTHER have not had it since.

## The sister outside and the thing in the chair acted: s47 to s59 (2027-01-01)
Plan, and every sound time: `movement.md`, fifth part. Code: `studio/rough10.luau` (wins over `rough3`, `rough4`, `rough5`); times in `T10`, each on its own frame. `scenes.py` now reads up to `rough10`.
- **June's doormat** is one sheet of ribbed mat round her (`studio/matwrap.luau`, made by `build_world.py`, kept as `Store.MATWRAP`). `bundle(x, z, yaw, y, face)` seats her in it: her straight R6 arms and legs are hidden, her boots stand under the hem. `set(lean, roll, tight, toes)` moves it all.
- A mesh with colours on its points comes out much darker and more orange than the numbers written: pick greyer and lighter ones. Its box is not centred on its points: take the middle away first, or it floats.
- The mouth of `blinkflat` is a small smile. For a sad shut mouth use the one of `aside`, for trembling lips the one of `strain`.
- `even(a, b, t)` is the copy's way of moving (one speed, dead stop); `tick10` walks her in equal steps on planted shoes.
- Roll on someone facing the lens: plus leans them to the right of the picture, minus to the left.
- An arm clamps when the point is further than 1.35 (him) or 1.1 (her) from the shoulder, without a word: if a held thing will not move, the body has to.
- A light that climbs a face (s53): a shadow lamp with a panel a third of the way, and the panel goes up.
- Someone big at the edge of the picture beside a small one (s54): turn the body so that the near shoulder points at the lens, and only the head at the other person. Side-on, the near arm covers the small one's face.
- Hidden limbs still count for the overlap check: fold them out of the step (`bundle`).
- A crown must stand up, points free, to be read as a crown (s55). Lying down it is a ring.
- s20: the puddle nearest the lens turned pink in the lamp light; it is taken away in that shot only.

## The ending acted: s61 to s71 (2027-01-01)
Plan, and every sound time: `movement.md`, sixth part. Code: `studio/rough11.luau` (wins over `rough4`); times in `T11`. `scenes.py` now reads up to `rough11`. With this every shot of the film is acted.
- **Tools:** `soaked` (June wet and muddy, mud toned for the light), `wet11` (the bent crown), `drops11`, `pool11`, `down11` (falls on both knees, toes stay), `chain`, `gaze`, `ring` (something that was hit rings out), `every` (two drawings in turn), `aim11` (the arm angles for a point, to blend from).
- **Brown mud in a warm lamp turns blood red.** Mix green into it (`soaked`).
- **Two people, one small:** the arm of the one behind hides his own face as soon as it reaches over her. One hand, from outside, then away.
- **Knocking on a wall above a lying head:** raise the arm until the hand shows clear of the hair; `reach` stops short, so move the shoulder joint the last bit.
- **Something tiny far away must jump (s70):** a shake alone is lost. Let light, angle and a small swing go together and die out over 4 to 5 frames.
- **A face behind a slot (s71):** what comes nearer also sinks out of the slot. Lift it as it comes.

## The six hard shots acted: s34, s43 to s46, s60 (2026-12-31)
`studio/rough7.luau`, last in line, so it wins over `rough2` to `rough4`. Plan, results and **the knock times for the sound**: `movement.md`, last part (also `HIS7` and `HERS7` at the top of `rough7`).
- **Tools:** `rap7` (height of a knocking hand, 0 on the hit's own frame), `lay` (turns the arm until the hand is that high over the table), `peas7` (peas jump in a wave away from the hand), `kneel7` (shins stay, the body turns over them), `streak` (drops stretched along their way), faces `smile0` to `smile16` and `held`.
- **The wet crown:** `studio/crown.luau` makes 46 models in `ServerStorage.Store.WETCROWN`, `F0` (points standing in the slot) to `F45` (out, sprung open). `build_world.py` makes them anew. `F45` can lie in s35, s36, s55 and s67, which still have the old crown of stacked pieces.
- `plant` and `tread` in `acting.luau` take a last number, how high a shoe lifts. Left out it is .2 as before, so s1 to s10 are the same. Long steps need .34 or the shoes drag.
- **Measure the hand end, not the arm.** The lowest corner of a lifted arm is the elbow: measured that way the hand hung half a stud over the table and the number said 0.
- A hand that must reach the table needs the body nearer: .3 to .5 stud forward on the chair.
- A crown whose points hang down reads as a flower, whatever the shading. Keep the points up and straight, with bare band between them; bend the band, not the points.
- Flap past 110 degrees turns into the wood of the door and shows as a loose bar: start it fully lifted.
- Water lit by a warm lamp turns into white beads: colour it much darker and bluer than it should look.
- s60: a low lens with the picture's middle lowered goes under the road (a blue slab over the picture). Lower the middle and flatten the tilt together.
- **One person passing in front of another:** let them move against each other. Walking on alone the copy hid June for 38 frames; with June swinging the other way it is 4 (7 if 80% counts as hidden). `out/three-knocks/motion/hide.py` counts it (this computer only).
- **The size gate measures everyone as a 5.4-stud adult.** A .72 child in a W can be about 20% of the height at most; 30% measures .42, which is an F. Sizes are locked by the rough cut: only zaiyh changes one. s60b (F) is such a choice.
- The speed check counts a zoom for half. A push alone scores low; let the lens follow something a little as well.

## The cast, dressed (2026-12-31)
All of it is the table `CAST` in `studio/cast.luau`, one line per person: hair, shirt, trousers, shoes, skin, height. Same names in `ServerStorage.Outfits` and same heights as the rough figures. After a change: `build_world.py CAST` (4 s; it also puts the two free shoe models back into `ServerStorage.Store` when they are missing).
| Who | Look | Keep |
|---|---|---|
| Brother | teal hoodie, dark jeans, brown shoes, short swept brown hair | no red; nobody else has this hair |
| June / Copy | one child, one pair of striped pyjamas, one hair colour. June: wild hair, green rain boots, `mud`. Copy: brushed flat, white shoes, paler skin | the Copy never has mud, crown or yellow |
| Mum | plum top, jeans, dark pinned-up hair | s1 and s5 show her twice |
| Teacher | grey jacket, white collar, long dark skirt, grey bun; `thin = .84` makes her body narrower at the same height | |
| Shopper / Keeper | green cardigan, brown bun / white shirt, brown apron. The shopkeeper of s26 is now `Keeper` | |
| Boy, Small | rust jumper / pale blue nightclothes, dark curls | |
| K1 to K5 | grey-blue and black hair / cable knit and long fair hair / green dungarees and two buns / purple and ginger / checked vest and long dark hair | never two the same in one crowd |

| Tool in `studio/` | What it does |
|---|---|
| `cast_look.py lineup Brother June:180 Mum:90:shock` | people side by side: turn and face after the name, `:up` from above, `--head` close (16 at most), `--black` as black shapes, `--try file.luau` tries other clothes without touching the cast. 7-12 s |
| `walk_look.py walk Brother June` | the approved walk on them, eight frames |
| `catalog.py hats Hat "straw hat"` | searches the Roblox catalog inside Studio and shows the results; 3 searches at a time or the pictures get too small to read their numbers. `ids 1,2,3` shows given ones |
| `audition.py` | puts free store models into `ServerStorage.Store` and shows them |

Learned: a store hair can be coloured with `tint` (it multiplies, so start from a light one; dark hair cannot get lighter). Tinted hair and heads are Plaster: SmoothPlastic made white patches in the lamps. A shirt that is open in front shows bare skin: give that person `under = WH`. Tinting June's wild hair made its sides see-through, so the Copy was coloured to match her instead. The boot's shaft is made in Studio and kept in `Store.BootShaft`; `build_world.py CAST` makes it anew.
The sneaker model has its laces at the back, so `shoes` turns it round; the soles have a painted tread because s23, s25 and s28 look right at them. Never cut the output of `build_world.py` short (`| head`): it stops half way and sets are missing.
`Moves.lua` places arms for a full-width body: if the Teacher ever walks with it, look at her shoulders.
Moved a hair for the new, bigger heads and shoes, nothing else in the staging: s7 (the lens drifts .2 further right, or her hair hides the arc from the check), s52 (the Copy's head started inside a plate), s64 (his kick touched her leg), crowns 18% wider and higher to sit on real hair.
**The Teacher's hair** (zaiyh, 2026-12-31: "I don't like the hair on the teacher", about 134988931540034). Three choices, A is on her until zaiyh picks. To swap, put the line in the `wear` of `Teacher` in `cast.luau`, then `build_world.py CAST`:
- A, high loose bun with sharp ends: `{ 13515117177, size = 1.05, up = .04, tint = { .66, .66, .69 } }`
- B, wavy bob with a side parting: `{ 13712196804, size = 1.12, up = .05, yaw = 12, tint = { .64, .64, .67 } }`
- C, long hair pulled back, no fringe: `{ 14901728261, size = 1.03, up = .04, tint = { .62, .62, .65 } }`

s7's arc passes with each (3.9%, 4.2%, 3.6% sideways). Tried and dropped: 13515114849 (brown roots), 16189214351 (reads as a man from the front), 72156772981063 (fringe over an eye).
Pictures of the cast: `renders/three-knocks/Cast *.jpg` (on this computer only).

## The two Junes
`who("June", ..)` = real: wild hair, green boots, then `mud(j)` (8 = a little, 16-18 = the storm) and/or `crown(1.02)` + `wear(j, k)`. `who("Copy", ..)` = brushed flat, white shoes, spotless, never a crown. Faces `perfect` and `toowide` are for copies. Yellow is only the crown.
Twins (s1, s5): two `who("Mum", face, nil, "OtherName")`, each needs its own name.

## HOME and PORCH, finished (2026-12-31)
The house, its rooms and the street are one file, `studio/housekit.luau`; the front door is in `setkit.luau` (ROOMS and OTHER use it too); `home_ref.luau` and `porch_ref.luau` only say which pieces, which way round and which light. Every place and every part name a shot takes hold of is the old one.
| Piece | What it is |
|---|---|
| the door | slabs round a real slot, frame boards with standing grain, raised panels, brass plate with a lip, knob, hinges, a round bolt, a chain of real links (4 parts each) |
| our house outside | lapped boards on stones, white trims, shutters, gable with a round window, tiled roof, a small roof over the door, lantern left of it |
| the street | `town(x, z, front, width, height, colour, lit window, {brick, chim, door, far})`: 13 houses on both sides, so s30 drives the panes of the set itself. Behind them the night, four bands a little lighter than the roofs |
| inside | board floor, dark panelling to 3.1 under a plain wall, beams, posts, plank table with turned legs, slatted chairs, cone lamp, clock, shelf with jars, ribbed bin, real coat and boots, the empty hook (hers) |
| trash bag | `studio/bag.luau` makes it as one mesh in Studio (folds, tied neck). `bagp(k)` hangs it by the neck |

Free store models, put back by `build_world.py`: can 5398624477, street lamp 11324928349, wall lantern 14176164328, lamp shade 10298928014, shelf 130330677724044, clock 13044963069, bush 8174229353, bare tree 2953179150 (s20), catalog coat 94716746126775.
**After every rebuild of a set run the flicker fix on it, while it is the set in the window** (take a still of it first): `ZF_ROOT=SET_HOME .venv/Scripts/python.exe scripts/roblox/zfight_fix.py projects/three-knocks`. It moves about 10 parts by .04. A set that is not in the window gives "no such set", which looks like a fault and is none.

## CLASS, OTHER and PARK, finished (2026-12-31)
`studio/placekit.luau` holds what they share (`mesh`, `planks`, `boards`, `desk`, `chalk`); `build_world.py` gives them the helpers at the top of `housekit.luau` too (ROOMS, SHOP and PHOTO get both as well) (down to `-- HELPERS END`). Names and places the shots rely on did not move: `TDesk..`, `HomeworkTray`, `BIN`, `CD_..`, `SWING_1..4`, `Hinge`, `Swing`.

| Set | What it is now |
|---|---|
| CLASS | three windows on the left throw the day across the floor; oak planks, mint walls with boards below, the board with sums, wire bin, children's drawings, pegs with bags. Desks are our own (`desk()`: steel tubes, oak top, bent back), made to the pupils: the store desk 13773403437 has a closed box where the thighs go and red blots like blood. Bookcase 11312820132, globe 17633595556. s47 clones the same desk to the back and takes `Lamp..` away |
| OTHER | teal wallpaper, white boards, marble tiles, pot with rolled umbrellas, coat stand 11443693510, two small and two big boots, post on a table, round mirror. The slide of s4 ends .3 from the wall: `clear()` takes the stripes there away |
| PARK | the lawn is **Terrain grass**, pines 14886003734, oaks 128707014921507, bushes, rail fence, hills. Round posts, net, slide, chains with links. Trees do not cast shadows |

- Terrain: the surface stands 2 above a fill, so fill to -2 for a floor at 0. Blades cannot be shorter than about .8 (`GrassLength` .1), and only `Grass` grows them. s18's lens is at .97, so its strip is `grass.luau`: three clumps of 620 thin bent blades each, one mesh, green painted on the points, laid along the lens's view. Material Plaster: SmoothPlastic gives white specks against the low sun. In gold light the pines are plain dark shapes (`pinesdark` in `rough5.luau`). The Terrain stays in the place, `build_world.py PARK` clears and refills it.
- `Fabric` draws black here: use SmoothPlastic. Text on a set part did not show in stills: chalk is drawn as strokes.
- **Checks after these sets (2026-12-31 evening):** flicker 0 pairs on CLASS, OTHER, PARK, PORCH, HOME; record check passes on 0-520, 520-959 and 1844-2114. On 1056-1371 only s33 fails, camera alone: its arc (17 degrees in the code) measures 1% sideways, on the edge of the limit; its camera was not changed.
- **`zfight_fix.py` moves parts in the open window only.** Every rebuild of a set undoes that: run it last, on that set.


## ROOMS, SHOP and PHOTO, finished (2026-12-31)
| Set | What it is now |
|---|---|
| ROOMS | his side: blue wall, bookcase 11312820132, moon poster, slippers, alarm clock, door to the hall with the front door at its end. Her side: pink stripes, paper flags, two drawings of the queen, window into the night, a castle of cardboard boxes behind the bed. The wall between is cut through (plaster, stud, plaster), with a worn spot on each side where they knock and tallies in pairs. Quilts, pillows and lampshades are meshes (`bedding.luau`) |
| SHOP | mint shelves with one thing per row (boxes, jars, bags), steel grid ceiling, lamps in a row, signs with pictures, three lit fridges, a till with belt and keys. Yellow only on the cereal boxes |
| PHOTO | one sheet of blue paper from a roll down to the floor, lighter behind her head; stool, two soft boxes, school wall with bars past the paper |

- `part("Blanket")`, `part("Pillow")`, `part("LampShade")` and `part("ShadeOff")` in a shot give the cloth piece instead of a block, same size and place (`SOFT` in `acting.luau`).
- The castle is plain cardboard, not yellow: yellow stays with the crown and the shop's boxes.
- s12: the shadow is a flat figure (round head under locks from `shadowhair.luau`, narrow body, one arm down, one fist up), every part apart from the next. June's own parts ran together into one block.
- s24: the dry patch is soft see-through ellipses on a SurfaceGui, no disc. s9 s6 s7 s47: K2 wears a buttoned cream knit, the heart is gone.
- s33: lens path turned round against the arc and the arc widened to 24 degrees (171 to 147); size and staging as before.
- The lens check looks at the whole box of a mesh. The blue paper is two pieces (sheet and floor), because the lens stands over the paper. `bedding.luau` is drawn .24 higher, to lie over legs like the block did. s39 and s68: her pillow stands against the headboard, or it sits in her legs.
- s10: one ceiling beam right before the lens is taken away (`clear`), it filled the top of the first frame with black.
- **Checks (2026-12-31, 20:20 to 21:10), `--check-only`:** flicker 0 on all eight sets. Pass: 0-190, 455-712, 959-1055, 1183-1371 (s33 now -10% sideways), 1844-1960. 191-454: all pass but **s7's arc (2% sideways, needs 3)**; its camera is the same as at 18:30, when it measured 4%; cause not found. 713-958 and 1056-1147, 1546-1670, 2949-3037: no fault of their own in runs that failed on s25, s27, s39 and s68. s25 and s27 pass since. **s39 and s68 not run again after the pillow was moved**: memory ran low.
- **Checks after the restart (2026-12-31, 21:10 to 21:45):** flicker passes on all eight sets. Pass: 0-190, 191-454 (s7's arc 4.1% with the new hair), 455-486, 1494-1545 (s39), 2886-2948 (s68). s2: the mother's arm went through the child's head at the end of the hug; it now swings down from the knock and lies round the child's back. s12: the shadow's hair has 85 thin locks instead of 31 thick ones.
- Studio grows by 100 to 400 MB with every check run (3.9 GB after the restart, 8.1 GB after 13 runs and about 150 stills). `ResetWaypoints` and clearing the actors do not give it back. Plan about 12 runs per start of Studio.

## The sets
| Set | Where things stand |
|---|---|
| HOME | front door z 0 (x -1.9 to 1.9, knob right, mail slot y 2.9), hall x ±4 to z 7, room x ±8 to z 36. Table top y 3.0, x ±3.4, z 13.8-16.6. His seat x -1.8, hers x 1.8, z 12.4, both look at +z. Lamp over the table. Coat on the left hall wall, bin and bag at x 5.6 to 7, z 9 |
| PORCH | the outside of the same door, step to z 3.9 (y .5), path, street z 20-34, houses behind it. Window above the door: floor y 11.05. Lamp post x -8.5, z 18.2 |
| ROOMS | his bed left, hers right, the wall between them at x 0, heads at that wall. Mattress top y 2.0, z -5.4 to -1.4. His doorway x -6.4 to -2.6, down the hall to the front door at z -34. Open side is +z. Round it, cut on the same plane: attic (`ATTIC_` parts and `Lid`, take both away for a look from straight above), joists, foundation, earth down to y -22 |
| CLASS | board wall z -10, door x 5.6-9.4, clock (4.45, 7.3), desks at z -1 and 3.4, bin (3.6, -5.6) |
| PARK | climbing tower at the middle, deck top y 7.2, open front edge z 2.9. Swings at (-14, 0), turned 50 degrees, `SWING_1` to `SWING_4`, their frame in the folder's attribute `Swing`. Picnic table (12, 12), top y 3.0, bench y 1.8. Pines and hills all round. The set's own light is noon (s7); `gold()` makes it late afternoon |
| SHOP | the aisle runs along z, shelves x ±5.5 from z -42 to 6. The tower of 20 yellow boxes (`BOX_1` to `BOX_20`) at (1.6, -1.5). Till z 7.3 to 9.1, top y 2.0 |
| PHOTO | blue paper, stool with its seat at y 1.9, two soft boxes |
| OTHER | another family's teal hall, white door at z 0 that works with `door(f)`, umbrella stand (3.0, 1.1) |

A shot can stand anywhere in a set: `o += V(x, 0, z)` right after `begin` moves everything in that shot (s18).

## Traps found
- PARK has the default blue sky by day. A sunset is `skycard(a, low, middle, high, sun x, sun y)` with `a` = the lens side of the shot; when `a` changes, change it there too.
- Trees and hills shade the whole park when the sun is low: their `CastShadow` is off.
- Studio's grass materials shine like water or go black in low sun. The lawn is Plaster.
- The shadow on the door in s12 is drawn, not cast: Studio blurs every shadow at that size. `shade()` in `rough5.luau` puts black plates (wild hair, fist, legs, gap for the slot) in a ViewportFrame at `ImageTransparency` .4. Its SurfaceGui must sit in StarterGui with `Adornee`; `begin()` removes the old one.
- A Neon part with 255 in red burns to yellow. Peach is about (200, 112, 82), for lamps and lit windows alike: yellow is the crown's. s30 is lit at 0, half dark at .5, dark from .8: take its still at .5.
- Twenty boxes flying (s15): let each one fly to its own place in a ring round the person and ride along with the cart. Real falling puts a box over the lens or empties the picture in half a second.
- A dark thing near the lens at the edge (the card's coat in s4) read as a black bar and cut a face: left out.
- Our Studio grew from 2 to 6 GB in half an hour of pictures and checks, and this computer has 16. Before a long run: save, close only our own window (by its process id), open it again. Tried on 2026-12-31: `build_world.py` alone brings everything back after a restart, cast and shoes included. Checking a whole third of the film filled the memory (7.3 GB, 0.4 GB free); check 8 to 10 shots at a time and look at the free memory in between.
- **After a restart everything was paler** (2026-12-31): the place file on disk opens with `ColorGradingEffect.TonemapperPreset = Retro`; the old window had Default, set by hand and written nowhere. `World.light` sets Default now. After every restart compare two stills with the ones from before: same average brightness, or something lived only in the window.
- Do not put a time limit on the check: cut off, it says "the check pictures were not made".
- `shot` measures sizes at the middle frame. A 30% pull that starts at .33 is still a W because the middle is under .30.
- This Studio drops the camera's roll unless the camera is held every frame. `rough_stills.py` holds it. A first frame rolled 10-20 degrees (s1) must be looked at in the recorded clip, not only in the still.
- The hall is 8 wide: a lens further than x ±3.4 at z under 7.7 sits in the wall and the picture is one brown board.
- Two people side by side are wider than an M or F frame. One nearer or half behind the other.
- `head(r, up, left)`: plus turns left, the same way as yaw. Over 55 looks broken.
- A small thing on the table is hidden by the seated person's own arm: `reach` the arm to a chosen point, not `arms`.
- The size check wants W under .30 of `v` measured at the person, not at the point looked at: a person nearer than `c` comes out bigger. A big person at the edge only counts when their middle is inside the frame.
- A person looking over a shoulder: arms make a body 3.6 wide. Put the middle of the near one about 45 degrees off the lens line, or it fills half the frame.
- Things on the table hide faces when the lens is at table height: take `Bowl`, `Pea`, `Plate` away or move them for that shot.
- `reach` cannot stretch: a child's arm ends 1.1 from the shoulder, his 1.35. Seated, that is z 13.7 at most.
- An opening door sweeps z 0 to 3.8 inside the house. Nobody stands there while it swings.
- See-through balls look like soap bubbles. Breath and mist: `wisps`.
- The middle still can be fine while the first half second is a sleeve or a door over the whole picture (s24, s36). Look at the first and last frame of every shot too: `--test s24:0 s24:.92`.
- Checking a few shots with `--from --to`: "camera too slow as a whole" is the middle of only those shots, not a fault. A flicker fault at y -900 is the parked door chain, out of every picture.
- In rain the camera check reads an arc by the background: also move `c` a little, against the lens, or it says "stands still".
- An R6 child is taller seated than standing. She stands up from a chair (s52) only when something near hides her feet.
- A person lying down: turn the root part, then look which way the face points. The top of the head to the lens shows only hair (s41).
- An arc of 10 to 16 degrees round a person who fills the frame reads as "stands still": move `c` as well, against the lens, about .1 stud a degree.
- Dark room: turn the set's lamps down with `dusk`, then give each face its own spot. Turning only the exposure down greys everything.
- After a change in `Faces.luau` or `cast.luau`: `build_world.py CAST`. A smile with shut eyes is `blink` (s69), `sleep` has a small round mouth.
- A kneeling grown-up cannot reach over a child's head. In s67 he stands stooped at her side and both arm ends come down with the crown.
- Someone sitting at the edge of a picture (s70): turn the body side-on. From behind, the arm on the inner side covers what we look at.
- Thin white lines low in night stills were guide lines of Studio's Select tool (`CoreGui.DraggerUI`), made again after every camera jump. `rough_stills.py` now hides them on every frame, as `studio_vrec.py` does while recording.
- An arm that reaches past a face: use the arm on the far side from the lens (s4), the near one covers eyes and mouth.
- A thing held between two small people in a dark room (s57): hold it out with both hands clear of the bodies, and light the floor behind it. A lamp on the thing alone does not show it.
- A hand on a bolt (s62): bring it in from below, with the lens a little higher than the bolt. A fist at bolt height covers all of it.
- Low lens on a street (s60): the road's share of the picture is set by the tilt. Look higher (`c.Y` 6.5, `p` 13) and the people stay the same size.
- An arc round a crowd (s47) reads as no arc when `c` moves the same way as the lens: move `c` against it. The nearest person at the edge decides the size: leave that chair empty.
- A pull with a big slide past things on the table (s13) is read as a zoom in, because the near plate slides more than the wall shrinks. Half the slide (.36 stud) and it reads as the pull it is.
- Two people knocking on one plank (s48): they sit at the deck's edge with the legs hanging down, the plank is a safety bar in front of them at y 7.75. Each uses the inner hand in front of their own chest, 1.4 studs apart, and only the one who knocks lifts it; the other hand lies still. The lift stays low (.36 for him), or the fist covers his mouth.
- Someone hanging behind another person (s15): move them sideways out of the first one's shadow, 1 stud, not the lens. Things flying on that side go over their head, never behind them: they cut through the legs.
- Steam: `wisps` with less light and bent ends (s11). As it comes, over a lamp-lit plate, it looks like light beams.
- Legs in a low close-up (s51): nearly flat, flatter goes into the step (`legs(j, 104)`), then they are under the picture. `huddle` alone puts the knees in front of the chin.
- `away(f, "Pane")` takes every part with those letters in its name, `Panel` too. Look at the names before naming a new part. A part borrowed twice in one shot used to be lost for good; `borrow` now remembers its first place.
- Haze (`grade`, `haze`) at night fades everything past 150 studs to pure black, the sky too. Both sets have it at 0.
- Neon in a dark colour comes out much darker and bluer than its numbers: test it on a still.
- **Studio turns an inserted store model the way the camera looks.** After a restart the lantern, clock, street lamps and jar shelf stood crooked (bars beside the lantern in s1). `store()` in `build_world.py` now points the camera straight first and marks the model `Straight`; a model without the mark is fetched again.
- A mesh made in Studio is drawn round the 0 of its points, not round its middle. Centre the points, or the piece floats (the school backdrop hung 8 studs up).
- Colour settings made by hand in the window are lost at a restart. They belong in `World.luau`.
- `zfight_fix.py` while a shot holds borrowed parts (chairs in s33): the next shot puts them back unfixed. Show the bare set first, then fix.
- A mesh made in Studio takes 20,000 triangles at most, and it is empty after the place is opened again: `build_world.py` makes the bag new.
- Fabric on small parts close to the lens is black noise (the mat in s50). Plain parts with thin darker rows read as woven.
- "No lens in a wall" means nothing within .3 of the lens. A finished set has trims where the rough one had air: `clear(f, V(lens), radius, "Panel", ..)` takes away only the named pieces that touch the lens (s21, s22, s65). `away` with a common name parks matching pieces side by side 900 studs down, where the flicker scan can see faces that the wall hid.
- **FIXED 2026-12-31 18:49** in `scripts/roblox/studio_vrec.py` (colour effects off while the card is up, card at the near plane; s39-s42 and s1-s5 pass). What it was: **s40, s41 and s42 could not be recorded** (ROOMS, found 2026-12-31). The recorder lines up its film by a white card 1 stud before the lens and wants it brighter than 235. `amber()` tints it to 218, and in s41 the bedroom wall stands in front of it (.31 from the lens). The check then says "stands still" about shots that move, or stops with "the check pictures were not made". It hits every batch of 30 frames that starts or ends there. Fix: take the tint off while the card is up, and hold the card closer to the lens, in `scripts/roblox/studio_vrec.py`, which every video uses. Until then check round them: s43 to s46 from frame 1671.
- `--from --to` looks at a few frames of each shot, so a fault on one frame (s22 at 850) shows in one range and not in another.
