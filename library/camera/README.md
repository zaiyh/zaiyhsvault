# OSCam: the Old Souls camera kit

Built in the prep chat (2026-12-13) after The Well v1 was scrapped (41 lens pops through walls, 80 of 123 shots
static, eye-level waist-ups from `close()`/`facing()`). **OSCam replaces close()/facing() as the default.** Every
move is from Old Souls' measured grammar (lab/MASTER-PROMPT.md "OLD SOULS CAMERA GRAMMAR", out/ref/os_clips/index.md).

File: `library/camera/OSCam.lua` (a ModuleScript source). Test bed: `library/test/` (see "Tested" below).

## The five moves

Every call is `(key, o, u, d, T) -> CFrame, vfov, focus`. `key` is the shot code, `u` 0..1 through the shot,
`d` the shot length in seconds, `T` the global time (drives the handheld drift). Return them from the shot function.

| move | use it for | Old Souls clip | what it does |
|---|---|---|---|
| `OSCam.push(key, o, u, d, T)` | the default: anyone doing something | 049, 010, 052 | lens low (hip for `full`, chest for `waist`), looking slightly up, eased push-in at 17%/s (about 19% closer on a 1.1 s shot), a small drift and tilt down, optional roll (max 1.5 deg). `o = { sub = rig, size = "full"/"waist"/"close", yaw = 25, roll, push, pan, dist, lens, aim, fov, to = Vector3 (subject moves), fg = "Barrel", avoid = {rigs}, profile = true (side-on face allowed), faceR (0 for a hug), still = true (held shot) }` |
| `OSCam.travel(key, o, u, d, T)` | walkers | 087, 119 | the lens keeps pace with a walker, in front walking backwards (`side = 0`), beside (`90`/`-90`) or 3/4 (`35`); the walker gains about 15% on it. `o = { a, b = the walker's HRP at u 0 and 1, scale, side, gain, size }` |
| `OSCam.jump(key, o, k, n, u, d, T)` | a long line: one setup cut into word-long pieces | 091, 014 | piece k of n, each about 22% closer than the last and pushing on its own, the aim rising to the next size down (full to waist); all pieces share one key and are checked as one path |
| `OSCam.ots(key, o, u, d, T)` | dialogue | 010 | behind and beside the listener's head, aimed at the speaker's face, a slow push; the listener's shoulder is foreground and never covers the face. `o = { speaker, listener, side = 1/-1, back, off, fov }` |
| `OSCam.wide(key, o, u, d, T)` | the first shot of every set | 044, 023, 000 | lens low (2.6) and far (24), wide (62 deg), slow push (or pull with `push < 0`), pan and a little roll. `o = { center, yaw (world, 0 looks to -Z), dist, lens, push, pan, roll, fov, aim, fg }` |

Level camera (from lab/old-souls-deep-look.md): every move is held to roll <= `OSCam.MAXROLL` (1.5 deg) and pitch
<= `OSCam.MAXPITCH` (6 deg), so verticals stay upright like his. `still = true` on a push makes a held shot that only
breathes (3% push): his median zoom over all frames is 3.8%/s, so about half his shots hardly move. Mix them in.

Shot sizes (`OSCam.SIZES`): `full` frames 8.6 studs (whole body in the set), `waist` 3.6 (dialogue), `close` 2.2
(peaks only, 3-5 per video).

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

## Camera height and lens (2026-12-13)
Old Souls uses the same classic R6 bodies and sizes we do. What made ours look chunky was the camera. Measured on
screen in full-figure shots: his head/torso width 0.65 and legs/torso 0.93; our old hip-height lens with fov 55 gave
0.43 and 1.43 (small heads, long thick legs). `M.SIZES` now puts the lens at chest/neck height, nearly level, with a
tight lens (full fov 38, waist 36, close 32): 0.57 and 0.94 in the living-room test. Stage actors facing the open
side of the set; a turning gesture (point) moves the head, so put the lens on the side the head turns to.
