# Camera grammar of the reference "old souls" (zaiyh, 2026-12-09: "the camera work needs to be on the quality of that")

Measured on zaiyh's upload (171.9 s, private; path in projects/liars-blue/notes.md "Art direction") with a tracker that
fits a zoom/pan/tilt/roll transform between frames (`scripts/cam_study.py <video> <out.json>`; run it on any render to compare):
139 shots, mean 1.23 s, median 1.07 s; **123 of 139 shots move** (16 static, mostly 0.1-0.4 s flashes).

| per shot | median | p75 | p90 |
|---|---|---|---|
| zoom change (push or pull) | 12.5 % | 27 % | 41 % |
| pan (frame widths) | 0.09 | 0.15 | 0.29 |
| tilt (frame heights) | 0.07 | 0.12 | 0.18 |
| roll (degrees) | 0.7 | 1.6 | 5.4 |
| shake (px of 360) | 1.1 | 2.8 | 5.3 |

Kinds of move: push in 91 shots, pull out 18, pan 78, tilt 76, roll 28 (Dutch, up to 22 deg), shake 64.
Our liars-blue v1 (old engine) for comparison: 78 shots, frame speed 4.8 vs the reference's 6.4, pulls 1 vs 18,
p90 zoom 30 % vs 41 %, p90 speed 8.0 vs 12.4: our moves were all the same push, smaller, and slower.

What the frames show (strips of 12 shots looked at, 4 frames each):
1. **It is a real 3D camera, not a zoom.** Foreground cribs, desk edges and the ring slide past (parallax); the camera
   dollies, orbits and cranes through the set. A flat 2D push never appears.
2. **Moves are fast, then settle** (ease-out): "Jonah's brother Gus" goes from full figure to chest-up in the first third
   of the shot and holds. Snap dollies on shocks, gentler ones on talk.
3. **Orbits with a Dutch roll** on tense beats (the spacewalk: -10 deg; the dad's shoulder: an arc of ~90 deg with
   -22 deg roll), level again on calm ones.
4. **Crane and tilt with moving things** (the comet over St. Mercy: tilt down + roll 15 deg); establishing wides rise or
   arc instead of sitting still.
5. **Pull-backs on quiet realisations and isolation** (about 1 shot in 8), and to lead a walker.
6. **Foreground objects** in the lens on most shots, and a constant light handheld drift; heavy shake only on impacts.

## Full study, every shot (2026-12-11, zaiyh: "study the whole entire video first")
Sheets: out/ref/os_study/os_1..6.jpg (each shot's first, middle and last frame plus its measured move), made by
scratch script os_sheets.py from cam_study.py's json. Read by eye, all 139 shots:
- **Shot sizes:** about 30 % close-ups (head and chest fill the frame), 40 % medium (waist or knees up), 15 % wides that
  open a place (hospital at night, space centre, Jupiter), 10 % object inserts on the noun being said (clock 9:41,
  poster, watch 4:12, "3" on the wall, lever, valve), 5 % effect or black frames. A character is never a speck: even
  the wides of a person keep them a third of the frame tall.
- **Angles:** almost never flat eye level. High 3/4 looking down on someone at a desk, crib or table; low looking up at
  anger, heroes and statues; over the shoulder from behind a listener's head (the crowd at the launch, Gus at the gate).
- **Foreground on most shots:** cake, desk edge, mug, name plate, chair backs, door frame, telescope, porthole ring,
  heads of the crowd. It slides past as the camera moves (parallax).
- **The usual move:** push in 20-45 % while drifting right 0.1-0.2 of a frame and tilting down 0.1 of a frame, fast
  then settling. Pulls (1 in 8) on reveals, isolation and walkers. Dutch roll 3-22 deg on tense beats, level on calm
  ones. Shake only on impacts and alarms. Orbits of 30-90 deg on big moments (the dad's shoulder, the spacewalk).
- **Walkers:** come toward the lens while the camera backs away; enter through doorways (the office door, the chamber).
- **Rhythm:** a cut every 1.2 s (our royals board: 1.7 s); a long sentence gets two angles of the same moment
  (wide then close, or the speaker then the listener).

## How the old Blender renderer did it (render_video.py `plan()`, deleted 2026-12-14; kept as history)
Every move ENDS on the approved storyboard framing; only the start differs.
- close-up: dolly in from 1 + k times the distance, k = 1.8 x the planned push (0.2-0.85), ease-out cubic;
  every 4th close-up an 18 deg orbit instead; planned push <= 14 % -> a pull-back.
- medium: orbit 22 deg + dolly; wide: crane (rise 30 % of the distance) or a 24 deg orbit, alternating.
- shake or whip-in in the plan: snap dolly (ease-out quint, k >= 0.6); whip-in = 32 deg yaw over 5 frames with motion blur.
- trouble act (the blue drop to "my school", the debate): orbits and dollies start Dutch at 7 deg and level to 2.5.
- handheld drift 0.18 deg (0.35 in the trouble act); impact shake 0.9 deg decaying over ~6 frames.
- the line of sight is ray-checked: a dolly start or orbit that would sit inside a wall or prop is shortened.
- per-shot overrides for the reveal (slow push on the hatch, tilt down the list, rack focus onto Grandma's name,
  whip + snap on "my school") and a slow rise on the last shot.
