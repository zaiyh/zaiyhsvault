# Reference videos

Videos zaiyh uses as the benchmark for the studio's shorts. Study the method only; never copy their story, world,
characters or designs.

## old-souls.mp4
- 720p YouTube Short, 171.6 s of narration, 767 words. Studies: lab/story-old-souls.md, lab/world-old-souls.md,
  lab/camera-old-souls.md, lab/reports/liars-vs-old-souls.md, lab/reports/royals-vs-old-souls-camera.md.
- Voice (measured 2026-12-11 with faster-whisper and librosa pyin): 268 wpm, median pause 0.18 s, median word 0.180 s,
  median pitch 186 Hz (middle half 157-224 Hz).
- Matching it with ElevenLabs Adam (132 Hz): `VOICE_PITCH_ST=5` with speed_up_voice.py / slow_section.py (one stretch
  pass), no extra high cut (zaiyh: a second pitch pass sounded "doubled", a high cut "muffled").
