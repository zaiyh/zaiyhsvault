# Animations from One More Second, saved for reuse (zaiyh 2026-12-24: "save all the animations for later use")

Every animation the video made, where its code lives and what it needs. All are pure functions of time, like
`R6Actions`: frame N can be rendered alone. Sources stay in `projects/one-more-second/studio/` (the `*_body.lua` files
are what you edit; `build_*.py` joins them into the `*Shots.lua` files that Studio runs).

Honest state: only the gait and the rig helpers were copied here as their own files. Everything marked "scene-bound"
has positions and timings of its scene written into it and must be lifted and re-timed before reuse. Nothing was
re-tested in the library after copying.

## Ready to lift (copied to `library/actions/`)

| file | what | how to use |
|---|---|---|
| `gait.lua` | **The Old Souls run, jog and walk** (approved by zaiyh 2026-12-23: "Great. It looks awesome."). Straight limbs on big pendulum swings that snap to the ends, body pitched forward, a bounce per step. `gait(r, kind, t, o)`, kind = `run` / `jog` / `walk`; `o.k` blends in and out, `o.rate` cycles per second, `o.ph` phase, `o.lean`, `o.armK` (0 when a pose owns the arms), `o.RA` / `o.LA` fixed arm poses. Returns the swing value. | A fragment, not a module: paste it into a shot file after `Act` (R6Actions), `rad` and `hash(s)` exist (hash is on line 26 of any `S*Shots.lua`). The caller moves the rig along its path; the gait only poses it. Mixamo run/walk clips were rejected for this style. |
| `OMSRig.lua` | `R.gauntlet(g, rootCF, t)` (the Man's gauntlet fingers closing as a chain), `R.lockers(school, name)` (locker doors), `R.door(m, deg)` (a hinged door). | ModuleScript source, needs the models it names. |

## In the scene files (scene-bound; lift the function and its constants)

| animation | file : function | scene | notes |
|---|---|---|---|
| Girl runs into the road, sees the car, stops | `v1_body.lua` : `mia`, `miaAt`, `miaDir` | scene 1 (street, the car) | run on `gait`, turn eased over 0.5 s |
| Car braking, nose dipping, headlights | `v1_body.lua` : `car`, `noseX`; `s4_body.lua` : `carAt` (brake, glow, spot) | scene 1 (street, the car) | |
| Boy sprints, reaches, grabs | `v1_body.lua` : `eli`; `s2_body.lua` : `eliRun` | scene 1 (street, the car) | |
| Device in the fist, button press, squeeze | `s2_body.lua` / `house_head.lua` : `devIn`; `s4_body.lua` : `device` | scene 2 (school corridor) | three rings spin, plunger travel |
| Press flash (white spikes and a growing ring) | `s2_body.lua` : `pressFX` | scene 2 (school corridor) | copied from Old Souls' watch press |
| Rewind (the world's clock runs at -1.4x, the hero stays forward) | each scene's `world(T)` driven by a reversed clock; `s4_body.lua` : `story` | scene 4 (street again) | no filter: only time is reversed |
| School bell swinging, door slamming and reopening | `s2_body.lua` : `bells`, `door` | scene 2 (school corridor) | |
| Janitor at the door with the mop | `s2_body.lua` : `harlan`, `mopAt` | scene 2 (school corridor) | |
| Girl's papers flung and falling | `s2_body.lua` : `sheets` | scene 2 (school corridor) | eight sheets |
| Corridor crowd and passers-by | `s2_body.lua` : `crowd`, `passers` | scene 2 (school corridor) | hashed phases so nobody is in step |
| Bin things thrown, cable tangle pulled out | `s2_body.lua` : `binThings`, `cablesAt` | scene 2 (school corridor) | |
| Juice cup tipping, spill, drops, ink bloom, and its reverse | `s3_body.lua` : `juice`, `juiceHome` | scene 3 (classroom) | the motion works; the MODEL was rejected as bland (lessons 2026-12-24): rebuild cup and liquid before reuse |
| Pupil sketching, pupil tying a shoe, class laughing | `s3_body.lua` : `owen`, `shoeBoy`, `class` | scene 3 (classroom) | seated actors via `seat` / `sit` |
| Rolling papier-mache pumpkin, rattling bench | `s3_body.lua` : `pumpkin`, `bench` | scene 3 (classroom) | |
| Mouth open on the syllables of a quote | `s3_body.lua` : `talk`; `house_head.lua` / `s4_body.lua` : `said` | scene 3 (classroom) | 0.09 s flaps inside the quote's time span |
| Backpack swinging on the shoulder, the grab by its loop, girl hanging from it | `s4_body.lua` : `bag`, `bagCF`, `hang`, `held`, `loopTop` | scene 4 (street again) | |
| Ball rolling into the road, neighbours raking leaves | `s4_body.lua` : `ballAt`, `rakeIn`, `rakers` | scene 4 (street again) | |
| Walking in at the doormat, wiping feet | `s5_body.lua` : `eliAt` | scene 5 (house entry) | |
| Mom out of the kitchen with a towel, rocks back a step | `s5_body.lua` : `momAt`; `house_head.lua` : `towel` | scene 5 (house entry) | |
| Hug with a stroke of the hair | `s5_body.lua` : `hug` | scene 5 (house entry) | two rigs |
| Draught through the open door: coats swing, leaves blow in | `house_head.lua` : `world` (gust), `leaves`; `s5_body.lua` : `entry` | scene 5 (house entry) | |
| Hall lamp, branch shadows, picture frames touched | `s6_body.lua` : `hallLife` | scene 6 (hall) | |
| Device screen lighting up with a picture and static | `house_head.lua` : `screen`; `s7_body.lua` : `glow`, `holder` | scene 7 (storage room) | |
| The Man: entrance, reach, the wrist catch | `s8_body.lua` : `man`, `boy`, `glow`; `OMSRig.lua` : `R.gauntlet` | scene 8 (the Man) | |
| Walking along a path (any polyline) | `house_head.lua` : `path`, `dirLerp` | scene 5-8 (house) | use with `gait` |
| Over-the-shoulder lens | `s4_body.lua` / `house_head.lua` : `ots` | scene 4 (street again) | a camera helper |

## Faces
- `OMSMoods.lua` and the `face(r, who, emo)` helper in every body file: the expression per character per beat.
- `oms_faces.py`, `oms_faces_upload.py`: how the face images were made and uploaded.

## Known weak spots (so they are not copied blind)
- zaiyh: "Some of the animations are clunky" (not located). 30 whole-frame jumps were measured inside shots s8, s16,
  s25, s28, s29, s34, s36, s40, s42, s44, s47 (video_check, whole video): turns and face changes done in one or two frames. Give them four or
  more in-between frames when reusing.
