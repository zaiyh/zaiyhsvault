# Stage 6: V1 first-scene clip

Ends with `v1_yes`. As soon as the first set, its cast and its shots work, before building the rest.

## Do
1. `overlap_check.py`: zero LENS lines. `tech_check.luau`: PASS (rigs, joints, accessories, faces, clips).
2. Record that scene (10-15 s) frame by frame with `studio_rec.py`.
3. `video_check` (motion, frozen, pops) and `look_check` on it. `shot_mix` on the real camera sizes, with `--part` (a V1 slice: every shot at its paper size; the W/F/C shares are judged on the whole video, zaiyh 2026-12-20).
4. Run `send-check.md`, write what passed into gates.json `"sent"`, then send zaiyh the phone copy beside an Old Souls
   clip of a similar beat. Say what to look at and the numbers.
5. Build the rest only after his yes. His notes on this clip apply to every later scene: add them to the stage files.
   Back Row V1 notes (zaiyh 2026-12-14), for every later scene: "Don't slack on the fine details" -> every set a shot
   sees is dressed where the lens looks (board writing, wall notices, props on desks: look_check detail >= 0.85x per
   shot, measured per shot, not only per clip); no actor perched on a chair; emotions read on the face at shot size.

## Checklist
- [ ] Zero LENS lines
- [ ] video_check + look_check PASS
- [ ] Send check done and recorded
- [ ] Sent beside an Old Souls clip

- NO JUMPS INSIDE A SHOT (lessons 2026-12-24, One More Second final vs Old Souls): no move covers more than a quarter of the frame in one frame; a fast turn or pan gets 4 or more in-between frames or becomes a cut. video_check runs on each scene's RAW pass before any grading; jumps are fixed in the shot file, never patched afterwards.
