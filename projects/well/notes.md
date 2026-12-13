# The Well Is Never Wrong 🪣 (`well`)

Decisions so far (newest last).

- 2026-12-13 (zaiyh): picked idea 1 after asking for an Old Souls-style turnaround; title changed to "The Well Is Never Wrong".
  Rule from zaiyh: no filler/nickname lines (now in skills/.../story-rules.md).
- 2026-12-13: script v1 (script.txt, 772 words, Old Souls length on purpose). zaiyh recorded it, so treated as approved.
  Spine and clue ledger: spine.md.
- 2026-12-13 (zaiyh): "accept the files in the vault": the royals/beats.md + library/sets/_sheet.png changes that were
  swept into commit 84ed938 stay.

## Stage 3: voice-over (2026-12-13)
- Raw read: ElevenLabs "Adam - Dominant, Firm" eleven v4 (2026-12-13T13_20_22) -> audio/narration_eleven.mp3 /
  narration_eleven_raw.wav (local only) + words_v1.json. 282.7 s, 164 wpm, 772/772 words aligned, 0 interpolated.
- `slow_section.py ... 390 534 1.5 0.272 1.1 0.51` (slow: "Creak." to "Ask Ned.", Gran's confession; the join at Creak
  sits in a 0.99 s pause) -> audio/narration.wav + words.json. No pitch change (zaiyh 2026-12-12: never pitch-shift).
- Result: 179.9 s, 258 wpm, section 82.0-127.2 s at 193 wpm, voice_check "no problems found".
  Sent to zaiyh as audio/Well voice v1.m4a.
- ffmpeg: a copy of imageio_ffmpeg's exe is at %LOCALAPPDATA%\ffbin\ffmpeg.exe; put that folder on PATH.

- 2026-12-13 (zaiyh): v1 (258 wpm, same speed-up as Name Bell's 265 wpm) is 'wayy too fast'. Made v2A (slow_section 1.3/0.3, section 1.0/0.55: 224 wpm, 207 s) and v2B (1.2/0.35, 0.95/0.6: 204 wpm, 228 s). Waiting for zaiyh's pick; then the 270 wpm target in lessons/voice_check gets replaced.
- 2026-12-13 (zaiyh): **v2B APPROVED** (204 wpm, 227.6 s). Copied to audio/narration.wav + words.json. zaiyh needs his PC: pause. Next: Studio visible -> look stills, home set, cast, cameras, framing sheet, QA reviewer.
