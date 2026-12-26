# Stage 2: voice-over

I make it; zaiyh handed this stage over (2026-12-14: "eleven labs will be added also so you won't need me for that").
`voice_yes` = voice_check PASS, written as "voice_check PASS <date>; zaiyh handed voice over 2026-12-14".
He hears it first in V1. If he dislikes the voice there, that's a rejection: lessons.md first, then fix.

## Do
1. Make the read with the ElevenLabs connector: the locked voice and settings from the last approved video
   (Star Gap: "Adam - Dominant, Firm", in `projects/star-gap/notes.md`). Never pick a new voice without asking him.
   If the connector isn't working, push-notify him and keep building sets meanwhile.
   Put it in `audio/` (gitignored); commit words.json.
2. Time it to ~205 wpm, the reveal slower:
   `slow_section.py raw.wav words_v1.json out.wav words.json <reveal from> <reveal to> 1.2 0.35 0.95 0.6`
   (scale the 1.2 for another raw pace). 265-270 wpm is too fast.
3. Run `voice_check.py` and listen-check the numbers below. No need to send it to zaiyh.

From here on I run every stage myself, and zaiyh sees the look (V1 + stills) and the finished video (three approvals, 2026-12-26; older videos: V1, V2, V3).

- Direction tags (zaiyh 2026-12-14, Shield Summon): write eleven_v4 delivery tags on every emotional line, the closing
  line above all ("Yes." had to be mad and menacing, not happy). Slow the reveal with the read + pauses, never a
  section speed below 0.95 (0.85 warbled at ~1:00 and was rejected).

## Checklist
- [ ] ~205 wpm overall, reveal ~163 wpm, median pause ~0.3 s
- [ ] voice_check: no problems
- [ ] Locked voice + settings used (no new voice without asking), VOICE_PITCH_ST too, even on a file zaiyh made
      himself; pitch Hz before/after written in notes.md (back-row 2026-12-14: "You need to alter the voice also")

## From past videos (lessons.md line refs)
- Re-voicing part of a read: same voice and settings, splice with ~0.34 s pause, re-align the whole file, shift every later cue. (153)
- Let the ending breathe: pauses around the last reveal and before the closing line. (671)
- Pitch toward Old Souls' ~186 Hz in the same stretch pass, never a second pass (Star Gap used VOICE_PITCH_ST). (108)

- AFTER ANY EDIT OF THE VOICE (lessons 2026-12-24, One More Second final vs Old Souls): scan the file for speech that runs straight into digital silence (a chopped word) and run `scripts/listen.py` on it against the script before it is used.
- CLOSING LINE SPEED (found by me 2026-12-25, Memory Shop): compare the last line's length in words_v1.json and
  words.json; it is never shorter than its section's speed gives. `speed_up_voice.py` alone still defaults the last
  sentence to 1.2x (pass a lower 8th argument); `slow_section.py` now caps it at the section's speed.
