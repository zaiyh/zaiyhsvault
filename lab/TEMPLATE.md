# The shorts template (approved by zaiyh, 2026-12-04)

Every new short starts from this. Reference videos: Cars v2 (`renders/cars_v2.mp4`, commit bbf47cb, zaiyh's favourite)
and Mirror draft 16 (`renders/mirror_draft16.mp4`), both on branch `renders/shadows-draft1`. The engine that made them
is on `claude/cars-recut` (Mirror's mirrors/shadows/stairs plus video 5's car driving, fluid motion and idle life).

## Pace
- Voice at about 200-210 words a minute: run `scripts/speed_up_voice.py <narration.wav> <words.json> <out.wav>
  <out_words.json> 1.12 0.18` on every raw ElevenLabs read (pauses capped at 0.18 s, a beat kept after key short
  lines, 1.12x with pitch kept). It re-times words.json, so captions, shots and sounds follow. Check the printed wpm;
  if a read is already fast, use speed 1.0.
- A new shot about every 1.5 s. Split any two-sentence shot into two angles (reaction close-up, over-the-shoulder,
  tighter push).

## Sound
- A Warrior SFX riser (`sfx/warrior_risers`, each under 6 s) on the hook at gain 10 with a small camera shake on its
  peak (`IMPACT(peak_frame, 0.3)`), then one on every hype moment (the rule breaks, the twist, the chase, the last
  line), peaking on the cue word (lead = `peak_s` from `peaks.json`), each file used once if possible.
- Kid reactions where they fit: a "Yeah!" (`yeah_kid`) on wins, a soft "hi" (`whisper_hi`) on a greeting or a sheepish moment.
- Pop-out punches on big reveals: a small shake (0.3-0.35) plus a pop on the word.
- Mix as Mirror and Cars: no music unless zaiyh gives a track, bed 7 dB under the voice.

## Look
- Never light a room with an outdoor look (DAY_FAIR). Rooms use INTERIOR_SUNBEAM (or a night/candle look) with
  practicals: a window sun shaft (spot with the "window" gobo), a warm lamp, and a rim light on the characters
  (see ROOM_LIGHTS and SUNBEAM_POST in projects/mirror/make_story.py: exposure 1.4, vignette 0.22, so nothing goes
  a third black). Lookoverrides replace whole keys: give a full "post" block.
- Outdoors: haze (fog density about 0.006) and walking townspeople behind the action.
- Depth of field on close shots (`cine.dof`, aperture about 0.002).
- Fluid motion and idle breathing are on by default in the merged engine; keep them.

## Rules (zaiyh)
- No clipping: nothing drives or walks through anything; space traffic and crowds out. Overlap is fine only when the
  plot calls for it (allow it in touch_ok.json for that shot and say why).
- No bare walls or sky behind anyone indoors (dress walls with paper, skirting and framed pictures, including the
  missing front wall that cameras and mirrors can see). Sky is fine outdoors.
- Characters face the way they move.
- One still per shot checked for dark, empty or bare frames before rendering; render on zaiyh's PC; give an ETA.
