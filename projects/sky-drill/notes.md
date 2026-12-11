# sky-drill: "Nobody Goes Above Ground"

## Stage 3: voice-over (2026-12-11, waiting for zaiyh's approval)
- Raw read: ElevenLabs "Adam - Dominant, Firm" (eleven v4), kept as `audio/narration_eleven_raw.wav` + `words_v1.json`
  (157 s, 151 wpm, clean: peak -0.6 dBFS, no clipping; aligner missed only "Grown-ups" ×2, interpolated).
- Studio default applied: `slow_section.py ... 348 395 1.6 0.272 1.28 0.51` (body 1.6x, reveal "The king looked up" to
  the end at 1.28x with longer pauses) -> `audio/narration_natural.wav` + `words.json`; then `pitch_voice.py` (+4) ->
  `audio/narration.wav`.
- Result: 90.3 s, 265 wpm overall, reveal 204 wpm, median pause 0.17 s, voice_check "no problems found".
- Next: zaiyh listens; on approval, stage 4 (cast sheets) in a new chat: "next video: sky-drill, continue from stage 4".
