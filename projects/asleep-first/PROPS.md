# Asleep First: props for the first clip (s1 to s14)

Made in Blender, 2027-01-01. Loaded into Studio by `studio/push_kit.py` and seen through the lenses of s1-s14 the same evening (not seen there: `af_badge`, `af_keys`, `af_telly`, which no lens of s1-s14 shows). Before that, the looks were judged on test renders of the exported files with stand-in light and grey R6 figures for size.
Scripts: `scripts/blender/props/asleep_kit.py` (everything but the dog), `shaggy_dog.py` (the dog), `af_cat.py` (the cat, made later the same evening, not yet seen in Studio), `asleep_look.py` (the card-side test views, one per card, written to `out/asleep-first/props/`).

## How to load
- **A** (one still piece): `.venv\Scripts\python.exe library/mesh/push_props.py <place> <folder> library/props/<name> ...`
- **B** (moving parts): with `REC_STUDIO` set, `scripts/roblox/push_glb.py library/props/<name>/<name>_parts.glb library/props/<name>/<name>_parts.json <name> <folder>`. Pivots arrive as attributes `<part>_at`, `<part>_axis`.
- **C** (the dog, painted): as `projects/pie/studio/push_vc.py` does for Biscuit. That script names the place "pie" and its folder: point it at this video first.
- Sizes are studs: wide x deep x high. Floor at 0 unless said. The Blender front (-Y) arrives as +Z.
- Set by hand after loading: `ice` Transparency .35, `icewater` .15.
- The MAX badge is the only orange thing. Library models with rust or orange were recoloured (sofa, telly, chair, lamp, hooks).

## By card
| Card | Model | New or library | Size | Load | Notes |
|---|---|---|---|---|---|
| s1 | `af_mailbox` | new | 1.3 x 2.3 x 4.8 | B | parts door, flag. Number 12 |
| s1 | `af_deckchair` | new | 3.2 x 3.3 x 4.2 | A | lowest point of the seat 1.35 |
| s1 | `af_cup` | new | 1.06 x .75 x .74 | A | coffee; handle to +X; steam is Studio's |
| s2 | `af_sofa` | library `lr_sofa`, new colours | 7.9 x 3.5 x 4.2 | A | seat top 2.05 |
| s2 | `af_lap_blanket` | new | 5.6 x 2.8 x 2.3 | A | same origin as the sofa; fell over a grown man's knees in the middle and a child's each side. Other seats: new drape needed |
| s2 | `af_telly` | library `lr_telly`, new colours | 4.4 x 2 x 5.8 | A | mint screen; flicker is a light in Studio |
| s3 | `af_porch_light` | new | 1 x 1.25 x 1.5 | A | origin on the wall; light at (0, -.75, 0) |
| s3 | `af_trash_can` | new | 2.5 x 2.2 x 3.4 | B | part lid |
| s4, s5 | `af_table` | new | 3.9 x 3.9 x 2.7 | A | top 2.7 |
| s4, s5 | `af_chair` | library `lr_chair`, new colours | 1.9 x 2 x 3.9 | A | seat 1.7 |
| s4, s5 | `af_toaster` | new | 2.9 x 1.6 x 1.7 with cord | B | parts toast, lever. Exported popped up: sink toast about .55 to start |
| s4, s5 | `af_cereal_box`, `af_bowl` | new | 1.3 x .6 x 2; 1.4 x 1.2 x .74 | A | box says MOON LOOPS |
| s6, s8 | `af_tub`, `af_ice` | new | 5.2 x 4.8 x 2.3; 4.5 x 4.5 x 1.4 | A | same origin. Ice leaves room for a sitting body; water at 1.5 |
| s6 | `af_ice_spill`, `af_ice_cube` | new | 4.4 x 7.1 x .5; .47 | A | spill shares the tub's origin; single cube for the sliding ones |
| s6 | `af_slipper` (twice) | new | .88 x 1.56 x .7 | A | toe to the front |
| s6 | `af_alarm_clock` | new | 1.1 x .7 x 1.6 | B | three o'clock; parts hour, minute, hammer, bells |
| s7 | `af_drip` | new | .24 x .24 x .67 | A | hangs from its origin, for the nose |
| s8 | `af_drumkit` | new | 10.7 x 5.5 x 8 | B | 151k triangles. Parts bass, tomL, tomR, floor, snare, stands, cymL, cymR, hat |
| s8 | `af_throne`, `af_stick` (twice) | new | 2.3 x 2.4 x 4.9; 1.9 long | A | seat top 4.85. See "changed" below |
| s8 | `af_lawn_lamp` | new | 2 x 6.8 x 6.3 | A | light at about (0, -1.35, 5.55) |
| s8 | `af_cat` | new (`af_cat.py`) | .8 x 2.9 x 2.3 (back 1.15) | C: `push_kit.py af_cat` | silver tabby, mid-walk, tail up. 53k triangles in 7 meshes (body, head, tail, 4 legs), biggest 15.9k; joints in `joints.json`, origin on the ground under the belly. Where: see below |
| s9 | `af_nurse_bag` | new | 2.3 x 1.4 x 2.7 | A | hang it at (0, 0, 2.6) |
| s9 | `af_keys` | new | .8 x .14 x 1.2 | A | hang from the origin |
| s9 | `af_hooks` | library `lr_rail`, new colours | 4.8 x 1 x .9 | A | four hooks |
| s9 | `af_fob_watch` | new, extra | .38 x .1 x .64 | A | pinned on Mom's front |
| s10 | tree | library `library/nature/real_oak` | see `library/README.md` | its own | not opened in this job. Grass and town are the set's |
| s10 to s14 | `af_badge` | new | 2.1 x .3 x 1.55 | B | parts back, flap; flap lifts about X. Orange 255,122,0 |
| s11 | `af_rug` | new | 11 across, .09 high | A | |
| s11 | `af_lamp` | library `lr_lamp`, new colours | 2.5 x 2.5 x 7.6 | A | light at 6.8 |
| s11 | `af_dog` | new coat on the `biscuit_fur` bones | about 3 long, 2 high | C | 326k triangles, 29 meshes; same parts and joints as Biscuit, no collar or tag |
| s11 | `af_dog_bed` | new | 3.9 x 3.3 x .9 | A | |
| s11 | `af_fort`, `af_fort_blanket` | new | 9.6 x 3.3 x 4.4; 6.3 x 3.9 x 3.7 | A | same origin |
| s12 to s14 | `af_chalk`, `af_chalk_ledge` | new | .62 long; 6 x .5 x .4 | A | ledge: wall at its back |
| s12, s13 | `af_tally_a` to `_d`, `af_tally_four`, `af_stroke` | new | about 1 x 1.1 | A | flat marks just off the wall. 40 fives make 200; `_four` then the stroke for "he adds one" |
| s13 | `af_chalk_max` | new | 5.2 x 2.2 | A | |
| s14 | `af_chalk_gus`, `af_chalk_zero` | new | 4.8 x 2.2; 1.9 x 2.6 | A | |
| s15 | `af_star_mug` | new | 1.3 x .94 x .94 | A | warm milk |

## Changed from a card, and why
- **s8: turn the kit about 28 degrees toward the lens, stool at 4 studs behind the kit's middle.** Seen square on from left 40, the left tom hid the drummer. Turned, her head is clear between the toms; the kit still covers her body.
- s8 "a cat leaves": the egg cat in `rough1.luau` walks outside the picture (by the lens numbers it is left of the frame from first to last). For `af_cat`: start about V(10.4, 0, -4.0), end V(9.4, 0, -6.3), turned A(0, rad(200), 0): open grass low on the left, face to the lens, about 55 then 46 pixels a stud on a 540-wide picture. Worked out from the lens and seen in Blender only, not in Studio. Tall grass may hide the white paws: scale 1.25 as the dog, or thin the grass there.
- s9: no coats are on the card, none were made. `coat_rain` (blue-grey) fits if wanted; `coat_duffel` is tan and may read orange in the warm hall.
- The black chalk wall, curtains, blinds, steam, moths, grass and town belong to the sets.
