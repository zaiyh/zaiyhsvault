# Stage 6: V1 first-scene clip

Ends with `v1_yes`: **the look, approval 2 of 3** (2026-12-26). The V1 clip AND a still of every set and every main character go to him
in one message, because he will not be asked again before the finished video: a room or face he has not seen here is a surprise at
the end. So every set is dressed and every main character finished (front, close-up, their strongest expression) before this is sent.
Write the stills' file names in gates.json `look_stills`; the send gate blocks the V1 clip without it. Say in one line what his yes
locks: faces, hair, sets, light, sharpness, movement style.

## Do
1. `overlap_check.py`: zero LENS lines. `tech_check.luau`: PASS (rigs, joints, accessories, faces, clips).
   Then a sheet of stills, first/middle/last of every shot, each beside its shots.md row: is the face, the hand, the prop and every word the row
   names really visible? And beside the approved look stills: same coat, wall and skin colours? (Class Photo V1 2026-12-26: reviewer 45.)
   After a failed review, the reviewer judges the new stills BEFORE the scene is recorded again (Class Photo V1: 45, then 45 again).
2. Record that scene (10-15 s) frame by frame with `studio_rec.py`, ONCE and RAW (`REC_POLISH=0`). Then grade the raw
   frames with `scripts/roblox/grade_frames.py <raw> <out> --set <mood>` (the recorder's own look pass on several cores,
   about 1 s a frame against 6.5 s in the recorder). Never record a scene a second time just to grade it. After a fix,
   re-record only the changed shot's frames (delete them first: the recorder skips frames on disk). Stage the scene as
   a batch and check it on one sheet before recording (lessons 2026-12-24 "25 to 30 hours is pretty high").
3. `video_check` (motion, frozen, pops) on the raw frames and `look_check` on the graded ones. `shot_mix` on the real camera sizes, with `--part` (a V1 slice: every shot at its paper size; the W/F/C shares are judged on the whole video, zaiyh 2026-12-20).
   The motion number is read on RAW frames, so a darker mood lowers it (Streetlight: exposure 0.6 -> 0.0 took the same
   animation from 74% to 66%): settle the set's mood before recording, and run video_check again after any mood change.
   Low motion is cured by something happening in the story (a lamp buzzing, a hand, a walker), never by the camera.
4. Reviewer on the clip (movement AND 100% crops, `review_sheet.py`), faults fixed; keep the sent clip: it is what approved_check
   compares with later. Run `send-check.md`, write what passed into gates.json `"sent"`, then send zaiyh the phone copy beside an Old Souls
   clip of a similar beat. Say what to look at and the numbers.
5. Build the rest only after his yes. His notes on this clip apply to every later scene: add them to the stage files.
   Back Row V1 notes (zaiyh 2026-12-14), for every later scene: "Don't slack on the fine details" -> every set a shot
   sees is dressed where the lens looks (board writing, wall notices, props on desks: look_check detail >= 0.85x per
   shot, measured per shot, not only per clip); no actor perched on a chair; emotions read on the face at shot size.

## Checklist
- [ ] A still of EVERY set and main character with the clip, each seen at full size by me; `look_stills` filled
- [ ] Zero LENS lines
- [ ] video_check + look_check PASS
- [ ] Send check done and recorded
- [ ] Sent beside an Old Souls clip

- NO JUMPS INSIDE A SHOT (lessons 2026-12-24, One More Second final vs Old Souls): no move covers more than a quarter of the frame in one frame; a fast turn or pan gets 4 or more in-between frames or becomes a cut. video_check runs on each scene's RAW pass before any grading; jumps are fixed in the shot file, never patched afterwards.
