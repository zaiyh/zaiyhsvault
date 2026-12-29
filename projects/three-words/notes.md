# Three Words: notes

## Voice take 1 (2026-12-29)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, an acting tag on every line, 711 credits. Flow RcfhfHIYV5G2tsfT4whQ. Raw 60.8 s, 174 of 174 words.
- `VOICE_PITCH_ST=3.5 slow_section.py raw.wav words_v1.json narration.wav words.json 107 173 1.2 0.35 1.03 0.5` (slow part = "He spent all his words on you" to the end), then trimmed at 51.33 s.
- The acting measured on the raw read: whispers about 105 Hz and -30 dB, birthday shout 283 Hz, "Alfie, lie flat!" 327 Hz and -13 dB, the peak of the file.
- The "t" of "flat" ends at 51.30, after a short closure. align.py put the end at 51.02, which would have chopped it. Whisper can hear that "t" as an extra word; it is not one.
- Voice files and mixes stay out of git.
