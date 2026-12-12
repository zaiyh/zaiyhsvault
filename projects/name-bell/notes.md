# Your Name Rings At Ten 🔔 (`name-bell`)

Decisions so far (newest last).

- 2026-12-12 (zaiyh): picked title 1 of 10, "Your Name Rings At Ten". Music: "Fallen Down"
  (`..\..\undertale-fallen_down_but_more_comforting.wav`, the Sky Drill track). zaiyh: no licence check needed ("my videos are on YouTube just fine").
- 2026-12-12 (zaiyh): "every story needs to be 10 out of 10" and "add more human nature": script rebuilt on the Old Souls
  script's technique (plain honest narrator, real dialogue, every detail planted and paid, reveal worked out in plain logic,
  fragments only at peaks, a human villain motive, repeated lines that change meaning). No whimsical lists, no nickname gag.
- 2026-12-12: script v2 approved by zaiyh (script.txt). 693 words, about 2:34 at 270 wpm; longer than the samples on purpose
  (Old Souls length and dialogue). Twist: the narrator reports Mum to the mayor and hands him the tower key; Mum was hiding
  the Silent kids from the mayor's mine; the narrator rings the mayor Silent with the rope patterns Mum taught them.
- Cast from the script: narrator (10), Mum (bell keeper), the mayor, two guards, Old Pell, Tam (grown, ~21), 11 other
  hidden kids, townsfolk at the ringing. Places: bell square on ringing day, home (Mum's coat), tower door at night,
  tower stairs, bell chamber, the mountain mine (Dad's story, a vignette).
- Next: stage 3, voice-over (ElevenLabs Adam as on Sky Drill, sped to ~270 wpm, pitch to 186 Hz per lab/lessons.md).
  Before stage 4: build the QA reviewer agent and auto-checks (lab/MASTER-PROMPT.md).

## Stage 3: voice-over (2026-12-12), waiting for zaiyh
- Raw read: ElevenLabs "Adam - Dominant, Firm" eleven v4 (2026-12-12T19_09_23) -> audio/narration_eleven_raw.wav (not
  committed, wavs stay local) + words_v1.json. 261.7 s, 159 wpm; aligner interpolated 5 words (bell, keeper., grown, ups, Dong.).
- Raw median pitch 130.1 Hz -> VOICE_PITCH_ST=6.19.
- `VOICE_PITCH_ST=6.19 slow_section.py ... 472 515 1.5 0.272 1.1 0.51` (slow section: "He sends me a list" to "handed him
  the key"; both joins sit in real pauses, 0.96 s and 1.05 s, true silence, no clicks) -> audio/narration.wav + words.json.
- Result: 157.3 s, 265 wpm, reveal 201 wpm, pitch 190 Hz, voice_check "no problems found". First try 1.6/1.28 was 284/230 wpm, too fast.
- Note: ffmpeg is not on PATH on this PC; slow_section needs a copy of imageio_ffmpeg's exe named ffmpeg.exe on PATH.

- 2026-12-12 (zaiyh): voice-over APPROVED as the original ElevenLabs take, no pitch change. A +0.4 semitone shift to match Old Souls sounded terrible (phase-vocoder artifacts), so never pitch-shift a narration. voice_compare.py showed the pitch and speed already match Old Souls.
- Mix: mix_audio.py --bed-db 2 --bed-tilt 6 --duck-db 3 --tail 2.03, Fallen Down, sounds.json (18 cues, new CC0 bell_big/bells_peal/door_creak/key_lock/footsteps_stairs/town_crowd).

- 2026-12-12 v1 rendered: out/Name Bell v1.mp4 (master, 233 MB) + (phone) 28 MB HEVC. Frames out/nb_frames -> post_frames -> public/blender/namebell; captions oldsouls; mix public/audio/namebell.wav. Reviewer agent (2 rounds) fixed: faces vs beats (Me scared in tense beats, Mum worried talk faces rbxassetid 90865500692994/97185580807302), rope over faces, B17/G10/G16/H3/H4/H8 reframes. QA left 9 stair-foot frames the reviewer judged not visible.
- Lesson: run the reviewer on the mids framing sheet BEFORE any full recording (zaiyh: 'too many failed attempts'); each full recording costs ~25 min.
