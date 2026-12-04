# The shorts template (approved by zaiyh, 2026-12-04)

zaiyh, on Cars v2 and Mirror draft 16: "These look awesome... This right here will be our new template. ... let's get
this going on every single project I make for these shorts." Start every new short from this file. Change a setting
only when zaiyh asks.

Reference renders (branch renders/shadows-draft1): `renders/cars_v2.mp4` (zaiyh's favourite) and
`renders/mirror_draft16.mp4`. Reference source: `projects/cars/make_story.py` (the "re-cut" block at the end) and
`projects/mirror/make_story.py`, on branch claude/cars-recut, which has both engines merged (car driving, fluid
motion, idle life, mirrors, stairs, silhouettes, the cinematic kit).

## 1. Pace
- Voice-over: ElevenLabs, raw file kept in `projects/<name>/vo_in/`. Convert it to `audio/narration_v1.wav` (mono 48 kHz),
  then `python scripts/align.py audio/narration_v1.wav script.txt words_v1.json`.
- Faster read: `python scripts/speed_up_voice.py audio/narration_v1.wav words_v1.json audio/narration.wav words.json 1.12 0.18`
  (pauses capped at 0.18 s, read 1.12x, pitch kept; words.json is re-timed, so nothing needs re-aligning).
  Target about 200-210 words a minute (Cars: 93 s -> 71.3 s, 206 wpm; Mirror: ~200 wpm). If a voice is already fast
  and comes out above 225 wpm, use speed 1.0.
- Cuts: about 1.5 s per shot on average (Cars 1.47 s, Mirror 1.54 s). Split any two-sentence shot into two angles.

## 2. Sound (one `add_sfx` block after the shots; see the end of projects/cars/make_story.py)
- Remove the old synthesized risers (`riser`, `riser_fear`, `riser_burst`).
- Hook: `warrior_risers/riser_05` at frame 0, gain 10, plus `IMPACT(41, 0.3)` camera shake on its peak.
- A Warrior riser on every hype moment (about 8-9 per minute-long short), `word` = the cue word and `lead` = that
  clip's `peak_s` from `sfx/warrior_risers/peaks.json`, so the peak lands on the word. Gain 4-6; softer on the ending.
  Keep each clip under 6 s (the permission's condition, see sfx/credits.json).
- Kid reactions: `yeah_kid` (gain -2/-3) on the wins, `whisper_hi` (gain 7, duck 9) on a sheepish moment.
- Pop-out punches on the big reveals: `punch(shot, word, 0.3-0.4, "pop_b" | "pop_c" | "pop_soft_in")` = a small shake
  and a pop on the word. About five per short.
- Mix: `python scripts/mix_audio.py projects/<name>/audio/narration.wav projects/<name>/words.json public/audio/<name>.wav
  --sounds projects/<name>/sounds.json --sfx-dir sfx` (no music file; synthesised pad, bed 7 dB under the voice).

## 3. Look and set rules
- Indoors: no open sky and no bare walls behind anyone. Every wall the camera sees is dressed (wallpaper, skirting,
  framed pictures; `_pic` / BED_ART in cars, HALL_FRONT in mirror). Sky is fine outdoors.
- Interiors lit as interiors: INTERIOR_SUNBEAM (sun shaft through a window gobo, warm lamp, rim light) or
  INTERIOR_CANDLE / GOLDEN_HOUR with a lamp and rim, never the outdoor DAY_FAIR preset. Set the lighting before the
  first shot is written (the Mirror draft 15 bug: shots written before the lighting block kept the old look).
- Depth of field on close shots, moving background life in every shot (walkers, traffic, particles), a moving camera.
- Check one still per shot (contact sheet) for dark, empty or bare frames before calling it done.

## 4. Build, check, render, deliver
1. `python projects/<name>/make_story.py && npx tsx scripts/build-video.ts projects/<name>`
2. `npx tsx scripts/collide_check.ts projects/<name>/final.json --allow projects/<name>/touch_ok.json`
3. Mix (above), then `npx remotion render src/index.ts Final out/<name>.mp4 --props=projects/<name>/final.json --gl=angle --crf=16 --concurrency=2`
   (about 1-1.5 minutes on zaiyh's PC).
4. Mux the wav in with ffmpeg (aac 192k) into `out/<name>_vN.mp4`; phone copy 720 wide at crf 24, pushed as
   `renders/<name>_vN.mp4` on renders/shadows-draft1, and sent to zaiyh straight away. Keep every earlier render.
