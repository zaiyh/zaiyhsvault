# Stage 2: voice-over

Ends with `voice_yes` (zaiyh's words).

Speed (zaiyh 2026-12-14, 6-hour target): once the ElevenLabs connector works, I make the read myself right after the
script reaches 10/10 (his locked voice and settings), and send script + timed voice to zaiyh TOGETHER for one yes
(fills script_yes and voice_yes). Until then:

## Do
1. zaiyh makes the ElevenLabs read and sends it. Put it in `audio/` (gitignored); commit words.json.
2. Time it to ~205 wpm, the reveal slower:
   `slow_section.py raw.wav words_v1.json out.wav words.json <reveal from> <reveal to> 1.2 0.35 0.95 0.6`
   (scale the 1.2 for another raw pace). 265-270 wpm is too fast.
3. Run `voice_check.py`. Send zaiyh the voice; he approves it.

From here on I run every stage myself, and zaiyh checks every video (V1, V2, V3).

## Checklist
- [ ] ~205 wpm overall, reveal ~163 wpm, median pause ~0.3 s
- [ ] voice_check: no problems
- [ ] zaiyh said yes

## From past videos (lessons.md line refs)
- Re-voicing part of a read: same voice and settings, splice with ~0.34 s pause, re-align the whole file, shift every later cue. (153)
- Let the ending breathe: pauses around the last reveal and before the closing line. (671)
- Pitch toward Old Souls' ~186 Hz in the same stretch pass, never a second pass (Star Gap used VOICE_PITCH_ST). (108)
