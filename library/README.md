# Model library (reused across every video)

**Code:** `library/camera/ShotFinder.lua` finds a lens that sees what the shot needs (`camera` skill). `library/actions/Contact.lua` puts hands on things
(`physical-contact` skill). **`library/scene-match/` builds, lights and animates a scene beside a reference (`scene-match` skill, the norm).** `library/actions/R6Actions.lua` holds R6 actions ([index](actions/index.md)). `library/camera/OSCam.lua` is retired as a shot chooser; old
videos still load it. Pictures to learn from: [references/index.md](references/index.md).

**Sets built the Old Souls way (2026-12-13):** `library/sets/living_room/` (SetLiving, a warm living room at night:
smooth parts, one palette, practical lights in frame, story signs): see its README. Build new sets the same way.

**Living room kit (2026-12-28):** `lr_sofa`, `lr_curtain`, `lr_window`, `lr_window_small`, `lr_telly`, `lr_table`, `lr_chair`, `lr_lamp`, `lr_rail`, made by `scripts/blender/props/living_kit.py` (soft `cushion()`, `loop()` cords). Into Studio with
`library/mesh/push_props.py`; painted meshes (monsters, suits) go through `library/mesh/`. Room that uses it: `projects/monster-dad/studio/living.luau`.

**F Class props (2027-01-01, first version, not approved):** `class_mirror` (8.7 x 16.5 tall, frame, letters, carved base, glass and marks apart), `toby_chair` (4.5 tall, R6 seat) and `class_badge` (1 wide, letters F D C B A S); `grandma_kit` (cottage and workshop: stove, pot, ladle, bowl, oil lamp, saw, plane, mallet, chisels, turned leg, wood curl, string, barrel, bucket, candle, mug, bottle, basket, broom, herbs, onions, chest, braided rug, red cloth over a tall shape; `scripts/blender/props/grandma_kit.py`), made by the scripts of the same name with `fclass_kit.py` (rounded boxes, wood grain, carved letters). Painted meshes: `to_studio.py`, then `library/mesh/push.py`.

**Default is Roblox-native** (zaiyh, 2026-12-11: models must look like Roblox): build with `run.py -- <root> --roblox <names>`. Each model is `<name>_rbx.glb`, one mesh per material with no painted texture, plus `<name>_rbx.json` giving each piece its Roblox Material and colour. After File > Import, set each MeshPart's Material and Color from the json (piece names match). The painted `<name>.glb` versions are kept only for comparison.

Every model built for a video lives here so the next video can reuse it (zaiyh, 2026-12-11: build once, recycle sets,
houses, walls and windows across videos). One folder per model: the .glb, its texture, a preview, and the Blender script
that makes it under scripts/blender/props/. Rebuild: `blender -b -P scripts/blender/props/<name>.py -- library/props/<name>`.
Into Studio: File > Import the .glb, tick Anchored. Record the Roblox asset ids below so a video can insert them without re-importing.

| Model | Kind | Size (studs) | Mesh id | Texture id | Script |
|---|---|---|---|---|---|
| wheelbarrow | prop | 3.1 x 3.3 x 6.0 | 139244810062665 | 115116553598527 | scripts/blender/props/wheelbarrow.py |
| crate | prop | 2.6 x 2.6 x 2.7 | - | - | scripts/blender/props/crate.py |
| barrel | prop | 2.6 x 2.6 x 3.4 | - | - | scripts/blender/props/barrel.py |
| table | prop | 6.0 x 3.4 x 3.1 | - | - | scripts/blender/props/table.py |
| stool | prop | 1.7 x 1.8 x 2.0 | - | - | scripts/blender/props/stool.py |
| bench | prop | 6.0 x 1.3 x 2.1 | - | - | scripts/blender/props/bench.py |
| lantern | prop (add a PointLight) | 0.8 x 0.8 x 1.8 | - | - | scripts/blender/props/lantern.py |
| mem_jar | prop, Roblox-native (glass = clear SmoothPlastic: real Glass hides see-through things behind it; name on a SurfaceGui in front of the label) | 1.4 x 1.4 x 1.8 | - | - | scripts/blender/props/mem_jar.py |
| mem_marbles_few / _some / _full | prop, Roblox-native, all Neon; sits inside mem_jar at the same origin (5, 12 and 34 marbles) | up to 1.0 x 1.0 x 1.3 | - | - | scripts/blender/props/mem_marbles_*.py |
| luggage_tag | prop, Roblox-native (writing on a SurfaceGui on the front, -Y) | 0.6 x 0.3 x 1.1 | - | - | scripts/blender/props/luggage_tag.py |
| shop_bell | prop, Roblox-native: brass door bell on a curled iron spring and wood wall plate (shake the whole prop to ring it) | 0.9 x 1.4 x 1.4 | - | - | scripts/blender/props/shop_bell.py |

## House kit (library/houses): 10-stud grid, origin bottom centre, front faces -Y. See scripts/blender/props/assemble_demo.py for how pieces fit.
| Model | Size (studs) | Fits |
|---|---|---|
| wall_plain | 10 x 10 | braced plank wall |
| wall_window | 10 x 10 | lit window, open shutters |
| wall_door | 10 x 10 | doorway 4.4 x 7.6 with step |
| door | 4.3 x 7.1 | origin at hinge; place at (-2.15, 0, 0.5) from wall_door |
| gable | 10 x 5 | on top of a wall (z=10), 45 deg roof |
| roof_panel | 11 x 7.4 | origin at ridge; ridge at z=15.3, tilt 45 deg about X |
| stairs | 4.4 wide, 1.8 rise | raised doors and porches |

## Cave kit (`library/cave/`, Roblox-native)
| Piece | Size (studs) | Use |
|---|---|---|
| cave_wall | 22 x 29 x 7 | rock wall, front +Z, pivot at back-bottom; tile every 17, scale 0.95-1.15, yaw jitter 6 deg |
| cave_ceiling | 24 x 24 x 5 | faces down with hanging rocks, pivot at top; tile every 20, random 90 deg turns |
| cave_floor | 24 x 24 | packed earth plus stones, pivot at surface; tile every 20 |
| rock_pile | 7 x 5 x 3 | corners and wall feet |
| stone_a, stone_b, stone_c | about 1 across | faceted ballast stones, one mesh each, coloured by the set; `library/props/make_stones.py` |
| mine_frame | 14 x 14 | timber support arch |
In Studio the templates live in `ServerStorage.CaveKit` and the Sky Drill cave is `workspace.CaveShell` (81 pieces, built 2026-12-11 over the terrain cave: walls x 158-242, z 1962-2046, floor y 2, ceiling 27.7).

**Clock tower** (2026-12-14, Star Gap): `library/sets/clock_tower/build.luau`, a part-built tower (plinth, quoins, lit arched windows, 4 round clock faces with numerals and hands, belfry + bell, stepped roof, star finial), 296 parts, ~63 studs tall. Set O / PARENT / TIME at the top and run it in Studio.

**Dress lights** (2026-12-14, Star Gap): `library/sets/dress_lights/dress.luau` turns flat Neon blocks into detail on any set (ROOT at the top): lit windows get mullions, curtains and a sill; lamp cubes get a lantern cage; bulb cubes become round. Idempotent. Lit-window glow reads amber, not lemon, at rgb(150,88,40) under the Star Gap grade.

**Near-realistic trees:** `library/nature/real_street_a`, `real_street_b` (13-15 studs, near the lens), `real_oak`, `real_pine`, `real_bush`, and `_far` versions for distance. Made by `scripts/roblox/grow_trees.py`; how to load them is at its top.
**City generator:** `projects/monster-dad/studio/city.luau`: `B()` detailed building, `far()` simple one, `tower()`, `car()`.

**Scaredy-Cat sculpts** (2026-12-30, one skin each, vertex colours; script in `scripts/blender/props/`, load with `library/mesh/push.py <place> <name> <json>`, place with `sculpt()` in `projects/scaredy-cat/studio/setkit.luau`): `mitten` knitted, sizes by scale; `shark` leaping, a child rides it;
`coat_duffel`, `coat_rain`, `scarf_hang` hang from a hook (script `hall_coats.py`); `splash` a sheet of water with fingers; `sandcastle` five bucket towers on a mound, flag and shells, 2.8 wide (script `sandcastle.py`); `lion` asleep on its paws; `zoo_rock` sandstone ledge; `cape_lap` a cape heaped over a sitting child's knees; `cape_tag` 6 x 8 close-up of a sewn tag, WREN in wax crayon; `quilt_over` / `quilt_fold` / `quilt_up` one patchwork quilt three ways: over stretched legs, pushed into a roll, held up to the eyes; `window_box` planted box 4.8 wide with ivy; `curtain_blow` curtain blown 3 studs into the room. `lr_bed` child's bed, 4.8 x 4.6 x 8.4 studs, matches the `lr_` living room.

- `library/props/bird`, `library/props/fish`, `library/props/wasp`: small sculpted joke animals (`scripts/blender/props/critters.py`), 1.3 tall, 2.8 long, 1.3 long; made for Scaredy-Cat s7, s8, s10. The wasp's part `wasp_wing` wants Transparency about .3.
- Animals, second version (2026-12-31: lion, shark, bird, fish, wasp): same size, origin and pose as the first, now with real fur, feathers, scales and folds. `scripts/blender/props/animal_kit.py` holds the shared helpers (skin, laid locks, tubes); `animal_view.py` renders a model through its shot's own camera without Studio, for before/after.
- `library/props/dog_bits` (`scripts/blender/props/dog_bits.py`): wet nose, eye glint, nose fold, bone tag and drool that sit on the store bulldog 100530811833168, whose own mesh is locked; put on by `Wear.dog()` in Scaredy-Cat.
- `scripts/blender/props/scaredy_bits.py`: `sea_top` a sea surface about 180 x 180 with waves and broken foam, fine in the middle; `zoo_bits` bone, straw and claw marks laid on `zoo_rock` at scale 1.15; `frost_hand` the frozen end of an R6 arm with nails and cracks.
- `library/props/school_bag`: sculpted school satchel with a long strap, strap top at the origin (`scripts/blender/props/school_bag.py`); made for Scaredy-Cat s73.
- **Asleep First kit** (2027-01-01): 46 `af_*` props in `library/props` (`scripts/blender/props/asleep_kit.py`): ice tub, drum kit, mailbox, deck chair, clock, toaster, nurse bag, blanket fort, braided rug, chalk marks and more, plus `af_dog`, a shaggy grey-brown dog on Biscuit's bones (`shaggy_dog.py`). Sizes and loading: `projects/asleep-first/PROPS.md`. Not yet seen in Studio.
