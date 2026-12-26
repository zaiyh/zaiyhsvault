# Stage 5: the shot plan (on paper, before any camera code)

Ends with `plan_yes`: zaiyh approves the plan together with the script (approval 1 of 3, 2026-12-26). After that, the plan is what gets built. Anything that changes it
gets asked first.

## The plan table (`projects/<video>/shots.md`)
One row per shot:

| shot | words | seconds | size | lens height + angle | who | WHAT THEY DO | camera move | foreground | Old Souls clip it copies | what that clip does | must not change |
|---|---|---|---|---|---|---|---|---|---|---|---|

- **Old Souls clip it copies**: a clip from `out/ref/os_clips/index.md`.
- **What that clip does**: what I actually see in it, with times and numbers, never just "watched it". Example:
  "0.0-0.4 s lens at chest height, 3/4 front; pushes in ~20%; he turns and points left; cut on 'gone'".
  Open the clip's frames to write it (first, middle, last frame at least). If the clip doesn't show what I wrote,
  zaiyh catches the misread here, on paper.
- **Must not change**: what zaiyh already approved in that shot.
- Any reference zaiyh sends (a fight, a VFX clip): the same treatment. Before using it, write its beats with times
  (wind-up, contact, flash, hold) and what to copy from it, and send that with the plan.

- Every row names its shot cookbook recipe (zaiyh 2026-12-15: "use the shot cookbook"; cookbook recipe column):
  `library/camera/README.md` "Shot cookbook" type, its OSCam call, aim and push from the targets table.

## Old Souls camera grammar (build every row from this)
- Lens LOW (hip to chest height) and CLOSE, wide-ish lens, a foreground object near the lens (rail, table edge, bush,
  door frame, a shoulder). Looking slightly UP at people. Never a lens in a ceiling corner looking down.
- People DOING something in every shot, framed full figure or waist-up IN their set, with the set readable behind them.
- Camera always moving: push-in by default; some pull out; travel with walkers (backwards in front, or beside); whip
  moves on action. Numbers: `old-souls-numbers.md`.
- Each set opens with a wide that shows the place off, then the coverage: wide, full, low 3/4, over-shoulder, insert.
- Cut on words: a line of 2+ s becomes 2-3 angles or a jump-cut push. Crowds packed tight and moving.
- Turn actors to face into the room, not into a wall, so the lens has space.

## Pacing (measured, `lab/old-souls-pacing.md`; zaiyh 2026-12-14: V3's cuts were too quick, a slideshow at the start)
- [ ] Shots grouped by sentence: same place/subject inside a sentence, a new place only at a sentence end
- [ ] Cuts on word starts
- [ ] Shots 0.8-2.0 s (our 205 wpm: ~1.2-1.4 s typical); under 0.6 s only as a jump-cut burst on one subject, 3 at most
- [ ] Hook: 0-3 s is ONE sentence in ONE place, camera moving and motion/VFX from frame 0; 3-10 s slows to 1.2-2.3 s, one shot per clause
- [ ] Holds of 2-2.8 s on the 6-10 story-turning lines; last third median ~1.0-1.3 s, only the final 2-3 lines hold long
- [ ] 10 fps sheet of our first 3.4 s beside his, sent to zaiyh before recording

## Count it on paper (fix the mix here, not after recording)
- [ ] Median shot <= 1.3 s, none over 3 s
- [ ] An action in every shot
- [ ] Every camera moves: seated talk and inserts get a slow push-in (Back Row 2026-12-15: 70 still shots left motion at
      52% of Old Souls; a push of 10% of the focus distance, push only, no turn, lifted it to 72%; a turn cropped faces) (lessons 2026-12-15)
- [ ] Mix ~25 wide / 30 full / 20 waist / 15 insert / 10 close-up; close-ups only on the 3-5 peak lines, eyes-to-chin, head whole
- [ ] <= 2 POV shots; a POV frames a FACE, never a ring of wall
- [ ] No setup used more than 2 shots in a row
- [ ] No-face shots <= 1 s, and only as inserts that name their line
- [ ] Every row names its Old Souls clip

## Compare before sending
Put 6 planned frames (one per set) beside 6 Old Souls frames of similar beats (`out/ref/os_shots/`): lens height,
framing, foreground, how busy. If ours look different, change the plan, not the reference.

## Placing cameras (after plan_yes)
- Every shot: the OSCam call for its type from the shot cookbook (`library/camera/README.md`, "Shot cookbook").
  OSCam replaced `close()`/`facing()`: it solves the angle on the real set along the whole move (no wall, arm or
  hair over a face, no back of a head, nothing in front of the lens).
- Never hand-place a camera on a person. OSCam errors "no clear path: restage the shot" = no clean angle: restage
  the actor or change the shot type.
- Keep shot codes in shot order everywhere.

## Camera numbers within 5% (zaiyh 2026-12-14)
Zoom and pan speed, the share of held shots, the shot-size mix, and where the face (or prop) sits per shot type: each
within 5% of Old Souls (ours/his 0.95-1.05), his number taken over all his shots of that type (`library/camera/README.md`
"Shot cookbook"). Measure on the real frames before anything is sent.

## From past videos (lessons.md line refs)
- Shoot an emotional beat as a sequence: establish, over-the-shoulder, the face, the prop, the clue. (716)
- The payoff word gets the biggest image. (276)
- Close-ups of an action frame the prop AND who it acts on. (137)
- Never a table between two characters with the camera side-on: over-the-shoulder, then a close-up. (361)
- Big props, horses and vehicles swallow the frame: frame part of them on purpose, from 3/4 above. (240, 304)
- Whips only on real reveals, and smaller; look at one mid-whip frame per whip. (125)
- No depth of field on a moving face with fixed focus. (750)
- Tracking: let the subject pass the camera instead of matching its speed. (442)
- Keep chins above ~62% of frame height, clear of the caption spot; check the last frame of each close-up. (365, 91)
- No view repeated within 3 shots (stricter than "no setup 3 in a row": use this one). (728)
- Every shot held longer than 1.5 s gets an acting beat in the plan (gesture, turn, step), so the motion check passes on actors and not on camera zooms. (lessons 2026-12-19, Shield Summon: zooms pushed camera zoom to 1.58x Old Souls)

- PAPER SIZE IS BINDING (zaiyh 2026-12-24, One More Second: "why is there 0 wides in this whole video? It's like you
  don't listen to the guides ahead"): 25 of 59 shots were staged closer than the plan and nobody measured until every
  scene was recorded. Run `shot_mix.luau` + `shot_mix.py --part` on each scene the moment it is staged, before ANY
  recording of it (raw passes too); a shot closer than its paper size is re-staged, never recorded. Make faces read
  inside the paper size (subject light, pose, lens height), never by moving the lens in. The scene run script must
  refuse to record on a size fail. (lessons 2026-12-24)

- CUT RATE (lessons 2026-12-24, One More Second final vs Old Souls): at least 0.9 shots per second of voice before the plan goes to zaiyh (`scripts/plan_count.py`).
- CAMERA STRENGTH (lessons 2026-12-24, One More Second final vs Old Souls): median push or pull at least 12 % per shot; every action beat (hit, catch, rewind, reveal) gets a fast move of 25 % or more with roll. Measured after recording with `scripts/roblox/cam_study.py <video> <out.json>` against `out/ref/os_cam.json`.
- EVERY SHOT IS BUILT FROM ITS PLAN ROW (lessons 2026-12-24, One More Second final vs Old Souls): size, lens, move, reference clip. Placing a camera by hand on a test still is a change to the approved plan and goes to zaiyh. An insert on paper stays an insert; no back of a head over 0.85 of frame height.
- MORE MOVEMENT (zaiyh 2026-12-26, Memory Shop V1: "let's try to up our movement going forward"): in every shot (1) the main
  person moves the whole body (steps, turns, crouches, leans), not only an arm or the head; (2) a second person or a big thing
  moves too; (3) something in the world moves (washing, boats, gulls, signs, steam, swinging lamp, tags). The move is already
  under way on the first frame. Held close-ups move in the face, hair and light. Do not get it from bigger zooms: V1's camera
  was already about 2.2x Old Souls' speed. Target: video_check motion at least 100% of Old Souls per scene. Paper sizes still bind.
