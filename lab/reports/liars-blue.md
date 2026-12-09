# liars-blue ("Liars Turn Blue Here"), Blender render, 2026-12-09

**Final 57.7 (first scoring) -> see the update at the end** = measured 58.0 x 0.7 + visual 57 x 0.3 (fresh-eyes sub-agent, stills only). The first video rendered in
the Blender engine. Scored with the Blender calibration in qa_score.py (ENGINE_GAIN: edges x1.52, frame change x1.28,
measured on this same story rendered by both engines; before it, 55.4). Rows below are from the uncalibrated run except
detail 25 (edge 5.1 %) and camera 60 (median 2.73).
zaiyh's verdict on the video: "love it".

## Measured (qa_score.py)
| Category | Score | Note |
|---|---|---|
| sound | 0 | the music tail runs to the last frame; target stops dead and holds ~1 s of silence |
| detail | 7 | edge density 3.3 % vs 13.6 %: Blender's soft light and motion blur |
| narration | 21 | 251 wpm vs 188: deliberate, zaiyh's ~270 wpm voice rule (lessons, liars-blue stage 3). Not a fault |
| camera | 50 | frame-to-frame change 2.14 vs 9.62; 5 % nearly still frames |
| arc | 61 | brightness x0.89 (target x0.74), warmth x0.87 (target x1.69) |
| colour | 71 | |
| captions | 81 | |
| pacing | 83 | 44 cuts/min vs 40 |
Timing (verify_final.py): every cut on its frame, captions complete.

## Visual (fresh eyes, 57)
Character 7, world 6, framing 6, camera angle 5, movement 5 (stills only), staging 6, lighting/colour 4, effects 6,
captions/faces 6, overall 5. Evidence: Grandma's blue skin close to her lavender sweater (1, 8); town shots 74-79 flat
beige daylight; Grandma shot from below with the lamp dominating (1, 7, 8, 23, 28, 40, 64), head cropped (26, 41);
captions over chins (3 Otto, 37 Mayor, 49 Otto); list 59-61 reads as abstract blocks; 22 an empty classroom.

## What to change next time
1. **End on silence:** mix with the music cut at the last word and ~1 s silent hold (mix_audio.py `--tail`), sound score 0 -> 5.
2. **Colour arc in Blender:** open bright/cool, end darker and warmer; the debate (74-83) wants golden hour, not flat day.
3. **Eye-level camera for seated people:** render_video.py camera_track lifts and tilts up on seated close-ups; keep the
   lens at eye height and the ceiling lamp out of frame.
4. **Chin above 62 % in every close-up** (also in Blender FACE_FRONT and pulls); check one frame per close-up.
5. **Blue must contrast:** no character whose outfit is near the "blue" skin colour (Grandma's lavender sweater).

## Update, 2026-12-09 (after zaiyh's 'fix and change it')
Re-rendered with frame_faces (chins above the captions, 49 shots reframed) in 26 min of frames (was 61) + 2.3 min encode.
Narration now scored against the house voice and the ending against the house ending (qa_score.py VOICE, HOUSE_END).
Measured 68.2; visual kept at 57 (not re-reviewed). Still open: Grandma's ceiling lamp in her close-ups; the caption over the
Mayor's chin on Grandma's TV (shot 37, the feed is a separate set); Grandma's hair top cropped in a few tight close-ups (24, 26, 38).
