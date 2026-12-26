# OSCam: the Old Souls camera kit

Built in the prep chat (2026-12-13) after The Well v1 was scrapped (41 lens pops through walls, 80 of 123 shots
static, eye-level waist-ups from `close()`/`facing()`). **OSCam replaces close()/facing() as the default.** Every
move is from Old Souls' measured grammar (lab/stages/5-shot-plan.md, out/ref/os_clips/index.md).

File: `library/camera/OSCam.lua` (a ModuleScript source). Test bed: `library/test/` (see "Tested" below).

## The five moves

Every call is `(key, o, u, d, T) -> CFrame, vfov, focus`. `key` is the shot code, `u` 0..1 through the shot,
`d` the shot length in seconds, `T` the global time (drives the handheld drift). Return them from the shot function.

| move | use it for | Old Souls clip | what it does |
|---|---|---|---|
| `OSCam.push(key, o, u, d, T)` | the default: anyone doing something | 049, 010, 052 | lens at chest for `full`, neck for `waist`, eyes for `close`, nearly level, eased push-in at 17%/s (about 19% closer on a 1.1 s shot), a small drift and tilt down, optional roll (max 1.5 deg). `o = { sub = rig, size = "full"/"waist"/"close", yaw = 25, roll, push, pan, dist, lens, aim, fov, to = Vector3 (subject moves), fg = "Barrel", avoid = {rigs}, profile = true (side-on face allowed), faceR (0 for a hug), still = true (held shot) }` |
| `OSCam.travel(key, o, u, d, T)` | walkers | 087, 119 | the lens keeps pace with a walker, in front walking backwards (`side = 0`), beside (`90`/`-90`) or 3/4 (`35`); the walker gains about 15% on it. `o = { a, b = the walker's HRP at u 0 and 1, scale, side, gain, size }` |
| `OSCam.jump(key, o, k, n, u, d, T)` | a long line: one setup cut into word-long pieces | 091, 014 | piece k of n, each about 22% closer than the last and pushing on its own, the aim rising to the next size down (full to waist); all pieces share one key and are checked as one path |
| `OSCam.ots(key, o, u, d, T)` | dialogue | 113 | behind and beside the listener's head, aimed at the speaker's face, a slow push; the listener's shoulder is foreground and never covers the face. `o = { speaker, listener, side = 1/-1, back, off, fov }` |
| `OSCam.wide(key, o, u, d, T)` | the first shot of every set | 044, 023, 000 | lens low (2.6) and far (24), wide (62 deg), slow push (or pull with `push < 0`), pan and a little roll. `o = { center, yaw (world, 0 looks to -Z), dist, lens, push, pan, roll, fov, aim, fg }` |

Level camera (from lab/old-souls-deep-look.md): every move is held to roll <= `OSCam.MAXROLL` (1.5 deg) and pitch
<= `OSCam.MAXPITCH` (6 deg), so verticals stay upright like his. `still = true` on a push makes a held shot that only
breathes (3% push): his median zoom over all frames is 3.8%/s, so about half his shots hardly move. Mix them in.

Shot sizes (`OSCam.SIZES`, 2026-12-14): `wide` frames 19 studs (a person small in the set), `full` 11 (whole body
with the set round it), `waist` 3.6 (dialogue), `close` 2.2 (peaks only, 3-5 per video). Recipes: "Shot cookbook" below.

## The lens never touches a part, first frame to last

Each move is checked along its WHOLE path (24 samples) with the same rules as `scripts/roblox/overlap_check.py`'s
LENS scan, with margins: no part within 0.6 studs of the lens (actors and `avoid` rigs included), nothing solid
2.8 studs ahead (actors ahead are allowed: a shoulder is foreground), the subject visible, and the subject's face
visible past set parts, props AND other actors. A blocked path tries other yaws, then closer, then higher, in a fixed
order, and keeps the first clear one (with foreground preferred). If nothing is clear it errors ("restage the shot"),
so a bad shot can never be recorded. The choice is cached per key; `OSCam.LOG[key]` says what was picked (yaw, distance, height, foreground).

Foreground (Old Souls' rail, crib edge, bush): the solver prefers angles with something solid in the lower frame
corners. If none, `o.fg = "<model name>"` puts a prop from `OSCam.FG` on the ground at a lower frame edge, part in
frame, and re-checks the whole move with it there. It never overlaps a wall or an actor.

## Wiring it into a Shots.lua

```lua
local OSCam = require(SS.OSCam:Clone())        -- or inline it like library/test/build_kit_test.py
-- every frame, before the shot function:
OSCam.SKIP = { workspace.ShotProps }           -- held props may touch the lens (overlap_check skips them too)
OSCam.ACTORS = workspace.Actors
OSCam.FG = workspace.OSFG                       -- foreground props (outside ShotProps), pivots at the bottom centre
OSCam.prep = solve                              -- Edit mode never moves Part1: solve rigs before the kit tests them
OSCam.frame()                                   -- parks unused foreground props
-- a shot:
shot(..., function(t, u, d, T)
  local g = rig("Gran"); at(g, spot, target); Act.play(g, "point", t)
  return OSCam.push("P1", { sub = g, size = "full", yaw = 35, roll = 4, fg = "Barrel" }, u, d, T)
end)
```

Rules that came out of testing:
- The kit solves a shot on the pose it first sees: warm each shot on its first frame (the test driver does this, so a
  resumed render picks the same path).
- Pose and place the cast BEFORE calling the kit (it tests faces and bodies), and park everyone not in the shot.
- An OTS listener keeps the arms down (flung arms covered the face line in every candidate).
- A subject that moves during a push (sits back, steps) needs `to =` its end HRP position, or it slides out of frame.
- No extra clip-fix or handheld in the driver: the kit already keeps the lens clear and moving.
- The lens must stay in front of the face (within ~70 deg): the backs of heads read as bad framing. Someone facing a
  wall (knocking at a door) has no room in front: pass `profile = true` to allow a side-on face (push only).
- The face test is a thin ray against the set and the subject's own arms, and a 0.3-stud sphere against OTHER actors
  (a thin ray grazed a listener's shoulder while the shoulder filled the frame). A hug puts two faces together:
  pass `faceR = 0` there. An OTS onto a speaker shorter than the listener needs a wider `off` (3.0) and the two
  standing about 4 studs apart.
- The numbers passing is not enough: look at the middle frame of every shot. Every framing fault found here (backs of
  heads, an arm over the face, a head cut off) passed overlap_check and video_check.
- Record with `--tiles` and `REC_BP=0.06 REC_GAMMA=0.3 REC_SS=1.0` on these sets: the default grade fails look_check
  (crushed blacks, white hair blown).

## Tested (2026-12-13, The Well's sets as a test bed)

`library/test/kit_shots.lua` (13 shots, 14.1 s, every move, people doing library actions in every shot), built by
`library/test/build_kit_test.py` into `library/test/KitTest.lua`:
- `overlap_check.py library/test/KitTest.lua --step 3`: 0 LENS lines, 0 pass-throughs, a face in view in every frame.
- recorded frame by frame with `studio_rec.py --tiles` (REC_BP 0.06, REC_GAMMA 0.3, REC_SS 1.0) -> `out/kit/final2/`,
  then a 0.5 px Gaussian soften (sharpness was 1.19x Old Souls) -> `out/kit/final2s/`:
  video_check PASS (0 frozen, 0 pops, motion 6.07 = 110% of Old Souls, median shot 1.1 s, 0 blown);
  look_check PASS on every 10th frame (sharpness 1.03x, detail 1.10x, brightness 1.04x, black 6.4 vs 8.5).
- phone copy beside the Old Souls clips: `renders/prep_kit_vs_oldsouls.mp4` (`library/test/side_by_side.py`).

## Shot cookbook (2026-12-14)

One recipe per shot type: his frame, ours, the call, what went wrong before. His frames are the middle frame of
the clip, half size, in `cookbook/` (all 8 on one sheet: `cookbook/os_sheet.png`). Ours are the middle frame of
the approved Star Gap final (`renders/star-gap/final`, frames from `projects/star-gap/sg_starts_v3.txt`) or, where
Star Gap had none, the test bed (`library/test/cookbook_shots.lua` on The Well's sets, stills in `out/cookbook_test*`),
half size; his row over ours: `cookbook/compare_sheet.png`. Heights are % of frame height
from the top; moves are measured (`out/ref/os_clips/index.md`). Lens heights on his frames are read by eye.
Distances below are what the code computes at scale 1 (`distFor(h, fov) x 1.1`), before the solver shortens them.
Mix: ~25 wide / 30 full / 20 waist / 15 insert / 10 close-up (`lab/stages/old-souls-numbers.md`).

### The targets: all 139 of his shots, not one frame per type (2026-12-14, zaiyh: "within 5%")
Every one of his shots labelled on its middle frame over a 10% grid: `cookbook/os_shots_labelled.csv` (shot, start,
length, type, face height, measured zoom and pan). Read by eye on 270x480 frames, about +-3 points.

| type | his share | face centre (% from top), median [middle half] | push per shot (median) | held |
|---|---|---|---|---|
| wide | 22% | 50 [48-51] | 5% | 13% |
| full figure | 19% | 47 [45-50] | 12% | 19% |
| waist-up | 28% | 47 [43-50] | 18% | 5% |
| close-up | 2% (3 shots) | 46 [45-52] | 35% | 0% |
| insert | 16% | 47.5 [43-57] (with a face) | 9% | 18% |
| over the shoulder | 5% | 47 [40-48] | 9% | 0% |
| crowd / action | 8% | 52 | 1% | 64% |

**His faces sit at ~47% in every type**, just above the middle, so the word under them (caption at ~67%) never
covers them. The per-type "his" lines below were read off one frame and are kept as examples; the targets are this table.
Gate: each shot's face within 5% of its type's number, measured exactly with `M.faces(i)` in the test driver
(`library/test/build_kit_test.py`: projects every posed head through the shot's camera). Movement: `look_deep.py`
camera pan, zoom and roll within 5% of his (pan 0.564 px/frame, zoom 3.82%/s).

Aims that hit it on the test bed (`library/test/random_shots.lua`; the kit defaults put faces at 33-42%):
wide `aim = 5.0` (push size "wide") or 3.35 (`OSCam.wide` in a room); full 4.45; travel 4.1; waist 4.2-4.4 (taller
or shorter cast); insert with face 4.5 (waist size); close 4.3 with `dist = 5`. Pass the push from the table
(`push = 0.05` wide, 0.12 full, 0.18 waist, 0.09 insert) and `still = true` on ~1 in 6. A subject in a cramped corner
can pin the lens at the 6 deg tilt cap (the aim then does nothing): restage into open floor.

Four kit facts every recipe below already allows for (checked in `OSCam.lua`, 2026-12-14):
- Roll is capped at 1.5 deg (`MAXROLL`): his +3/+5/-10 rolls can't be copied; never pass `roll` above 1.5.
- `OSCam.wide` ignores `people = {...}`. Put the people in `avoid` (keeps the lens out of them), then look at the
  middle frame: no call guarantees they are in shot.
- `OSCam.ots` defaults to fov 50, wider than the tight-lens rule (36-38): pass `fov = 38`.
- A CFrame subject (inserts, backs to camera) skips every face test: check those frames by eye.

**1. Wide / establishing** (`cookbook/os_wide.png`, clip 044, 1.2 s)
- His: Space Center front, sign and logo across 30-45%; one small figure walking (man in a hat), ~20% of the frame tall,
  feet at ~78%; lens low and level, empty paving as the bottom quarter. Push 19%, pan R 0.10w, tilt down 0.13h, roll +3.
- Ours (`cookbook/our_wide.png`, Star Gap A1, `size = "wide"`): the daughter in the night garden, ~25% of the frame
  tall, feet at ~61%; mansion behind, flower-bed edge as foreground bottom right. Matches his; our person sits higher.
- Call: `OSCam.push("A1", { sub = rig, size = "wide", yaw = 30, fg = "Bush" }, u, d, T)` (lens 3.4, aim 3.4, fov 40,
  frame 19 studs at ~28.7 away; person ~0.28 of the frame). This is the default: it keeps the chest-height, tight
  lens, so the R6 proportions hold. Only for a set with no one in it, or a crowd with no one person to hang it on:
  `OSCam.wide("A1", { center = groundPos, yaw = 0, dist = 24, lens = 3.4, fov = 40, push = 0.12, pan = 0.15, fg = "Crate", avoid = { rigs } }, u, d, T)`
  (the kit's own defaults, lens 2.6 and fov 62, are the old low, wide lens that made people look chunky; go
  wider only on an empty set). Small room: `size = "wide"` wants ~29 studs and finds no clear path (Gran's home,
  test R6); use `OSCam.wide` at the room's own distance (R6: `dist = 14, lens = 3.4, fov = 40, aim = 3`).
- Avoid: cameras through walls; a big set needs a real wide that stops short of the wall, not a "wide" that is
  really a full (Star Gap V3b pulled 19 of them back). One wide opens every set.

**2. Full figure in the set** (`cookbook/os_full.png`, clip 091, 0.9 s)
- His: man standing behind his desk, head at ~40%, cut at the shins (~55% of the frame tall); desk edge as
  foreground on the right; window blinds and rocket models behind. Lens about his chest, level. Push 37%, pan R
  0.15w, tilt down 0.16h.
- Ours (`cookbook/our_full.png`, Star Gap A24, `size = "full"`): the kid with his head at ~28%, legs hidden by the
  clutter in the bottom third (foreground), the street behind. Close to his; his shows more of the body.
- Call: `OSCam.push("A4", { sub = rig, size = "full", yaw = 35, fg = "Crate", avoid = { other } }, u, d, T)`
  (lens 3.6 = chest, aim 2.9, fov 38, frame 11 studs at ~17.6 away; push 17%/s x d, clamped 12-35%).
  Add `still = true` on about half of them (3% breathe): his median zoom over all frames is 3.8%/s.
  Small room: pass `dist = 9` (test R8); the solver may still close in to a waist-up there, so check the frame.
- Avoid: sets hidden behind the actor (V2: the solver's pull-ins made half the "full" shots waist-up; run
  `shot_mix` on the real camera). Actors face the open side of the set, not a wall.

**3. Waist-up (dialogue)** (`cookbook/os_waist.png`, clip 052, 0.8 s)
- His: angry boy, head and chest fill ~70% of the width, eyes at ~40%, frame cut at the belt; the building and
  its red lamps readable behind. Lens just under his eyes. Push 21%, pan R 0.09w, tilt down 0.07h.
- Ours (`cookbook/our_waist.png`, Star Gap A39, `size = "waist", dist = 7`): Dad's eyes at ~58%, the top third
  empty wall. GAP: his eyes sit at ~40%. Tested (test bed C4/C5): on a standing person the default puts the eyes
  at ~27%, and `aim = 3.6` cut the top of the head off. So the aim is right for standing people; a face that sits
  low (A39) means the subject's head is lower than a standing head (sitting, bending): then pass `aim` = the
  head's height over the feet minus 0.6.
- Call: `OSCam.push("A10", { sub = rig, size = "waist", yaw = -30, avoid = { other } }, u, d, T)` (lens 4.0 = neck,
  aim 3.9, fov 36, frame 3.6 studs at ~6.1 away). A line over 2 s: `OSCam.jump("A73", { sub = rig, size = "waist", yaw = 15 }, k, n, u, d, T)`, n pieces each ~22% closer.
- Avoid: a table between two people with the lens side-on (use 4 instead). No view repeated within 3 shots.

**4. Over the shoulder** (`cookbook/os_ots.png`, clip 113, 3.5 s)
- His: the listener's sweater shoulder is the bottom-right ~25% of the frame, the speaker's face at ~47%, centre,
  framed by a round porthole, the red lever at left. Lens at the listener's shoulder. Push 64%, pan R 0.20w, tilt
  down 0.25h. (He has few true OTS shots; 010, which the kit names, is a two-shot behind crib rails.)
- Ours (`cookbook/our_ots.png`, test bed C1, `fov = 38`): Gran shouting, face at ~40%, the listener's shoulder as
  foreground bottom left, the cottage behind. Matches his.
- Call: `OSCam.ots("O1", { speaker = a, listener = b, side = 1, fov = 38 }, u, d, T)` (back 3.0, off 1.8, lens 0.45
  below the listener's head, push 12% + 0.3 slide; `fov = 38` because the default 50 is too wide). Speaker shorter than the listener: `off = 3.0`, ~4 studs apart.
- Avoid: the listener's shoulder or flung arm covering the face (listener keeps arms down); the back of a head.

**5. Insert (prop)** (`cookbook/os_insert.png`, clip 056, 1.5 s)
- His: the watch (the line is "4:12") held up to the lens at ~44%, middle right; the boy's face behind it, upper left,
  so the insert still has a face. Push 30%, pan R 0.10w, tilt down 0.11h.
- Ours (`cookbook/our_insert.png`, Star Gap A10, a waist push on him, not a CFrame insert): the star held at
  chest height (~75%), his grin at ~50%. The same idea as his (prop + face); his prop sits higher (~44%).
- Call (no insert move in the kit): a waist push on the person holding the prop, aimed between the hands and
  the face: `OSCam.push("I1", { sub = rig, size = "waist", yaw = 20, aim = 3.4, push = 0.27 }, u, d, T)`. Test bed C8
  (`cookbook/test_insert_face.png`): face at ~25%, the book across the bottom third. It keeps the face test.
  Tested and rejected (C6): a CFrame subject aimed at the prop (`size = "close"`) gave an unreadable frame of
  arms and table, with no face.
- Avoid: no-face inserts over 1 s, and only one that names its line; frame the prop AND who it acts on.

**6. Close-up (peaks only, 3-5 per video)** (`cookbook/os_closeup.png`, clip 136, 2.8 s)
- His: crying face fills ~75% of the width, hair top ~11%, eyes ~39%, beard/chin ~61%, caption at ~67%; jacket and
  red-lit wall behind. Barely moves: push 7%, roll +5 (ours stops at 1.5).
- Star Gap A5 (kit defaults): cap at ~25%, eyes ~52%, mouth ~75%, chin out of frame: too tight and too low. The
  kit aims at the head centre (aim 4.5), so the eyes sit mid-frame. Test bed C2 (`cookbook/test_closeup_default.png`)
  showed the same: head top cut, chin at ~75%.
- Ours (`cookbook/our_closeup.png`, test bed C3, `aim = 4.2, dist = 5`): head top ~10%, chin ~57% on the middle and
  last frame. Matches his. (The test pose "startled" turned the head away: pick an action that faces the lens.)
- Call: `OSCam.push("A5", { sub = rig, size = "close", yaw = 10, aim = 4.2, dist = 5 }, u, d, T)` (lens 4.4 = eyes,
  fov 32, frame ~2.6 studs). Use `still = true` for a held peak like his. Avoid "cry" in a close-up test: the
  hands cover the face.
- Avoid: too many close-ups (Bell); a chin below 62% of the frame height (check the LAST frame, the push lowers it).

**7. Travel / walk-with** (`cookbook/os_travel.png`, clip 087, 0.9 s)
- His: boy walking through a doorway toward the lens, head at ~33%, feet at ~78%; the door frame dark at both
  edges as foreground; lens at his chest. Push 12%, pan R 0.10w, shake 2.7.
- Ours (`cookbook/our_travel.png`, Star Gap A18, `side = 35`): the rich man walking and waving, head at ~33%, feet
  at ~62%; hedge as foreground, mansion behind. Matches his, a little smaller.
- Call: `OSCam.travel("A18", { a = hrpStart, b = hrpEnd, scale = s, side = 35 }, u, d, T)` (side 0 = in front walking
  backwards, 90/-90 beside; full size at ~16.8 away; the walker gains 15%; linear, handheld 0.45).
- Avoid: matching the walker's speed exactly (let them gain/pass); a 3/4 behind that shows two backs for 1.5 s
  (Star Gap A36 went side-on, `side = -90`).

**8. Whip (real reveals and action only)** (`cookbook/os_whip.png`, clip 033, 2.7 s)
- His: an astronaut tumbling past the lens on a spinning ring, motion-blurred, stars behind. Pull 8%, tilt up
  0.18h, roll -10, small shake.
- Ours (`cookbook/our_whip.png`, test bed C7): a fast push on V5 pointing. It reads as an ordinary push, NOT a
  whip: no blur, no roll. GAP: the kit can't whip.
- Call: no whip move in the kit, and roll is capped at 1.5 deg (`MAXROLL`). Until one is added (a code change,
  zaiyh's OK first), use the fast push only where an ordinary push is fine:
  `OSCam.push("W1", { sub = rig, size = "full", push = 0.35, pan = 0.25, roll = 1.5 }, u, d, T)`.
- Avoid: whips anywhere but real reveals, and keep them small; look at one mid-whip frame per whip.

## Camera height and lens (2026-12-13)
Old Souls uses the same classic R6 bodies and sizes we do. What made ours look chunky was the camera. Measured on
screen in full-figure shots: his head/torso width 0.65 and legs/torso 0.93; our old hip-height lens with fov 55 gave
0.43 and 1.43 (small heads, long thick legs). `M.SIZES` now puts the lens at chest/neck height, nearly level, with a
tight lens (full fov 38, waist 36, close 32): 0.57 and 0.94 in the living-room test. Stage actors facing the open
side of the set; a turning gesture (point) moves the head, so put the lens on the side the head turns to.
