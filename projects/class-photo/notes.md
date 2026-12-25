# Class Photo (`class-photo`): notes

Started 2026-12-25. One of a batch of three ~35 s videos (raffle, blue-door, class-photo) that zaiyh asked to take to
an approved shot plan on paper while Roblox Studio is busy with Streetlight and Memory Shop.

## Decisions so far
- Length: about 35 s (zaiyh: "let's do about 35 seconds") = about 120 words, at least 32 shots.
- Idea picked by zaiyh from five pitches: "Do 1, 2 and 4. Script the raffle, blue door and class photo; leave the other two". See `idea.txt`.
- Script draft 2 (second pass done, script_check clean on rhythm and uniqueness): 119 words = 0:35, draft 3 adds the stake "Count it, and the extra one has to go" and the last line "Tomorrow, she gets the whole chair". Title offered first: "Don't Count The Class Photo 📸".
- Sent to zaiyh for `script_yes` on 2026-12-25 with title options, hooks, the 10/10 table and the one round of questions. APPROVED 2026-12-25 (`script_yes` in gates.json).
- Story changes from the pitch, flagged to zaiyh: the lunch tray clue is replaced by his little sister Junie being in his class this year and sitting on half her chair; roll call kept.

## Hours (plan from lessons point 1, scaled to 35 s)
Script and voice 0.5 h, sets and look 1 h, shot plan 0.5 h, first scene 0.5 h, storyboard 0.5 h, recording 0.6 h,
final 0.5 h. Total about 4.1 h. Spent so far: script, about 0.25 h (a third of the batch's 0.75 h).

## Voice take 1 (2026-12-25)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, a delivery tag on every line, 440 credits.
  [ElevenLabs flow](https://elevenlabs.io/app/flows/dGNko7nynGNLNXJ95KP4). Raw 46.8 s, 152 wpm (long tagged pauses),
  119/119 words, none interpolated.
- `slow_section.py raw.wav words_v1.json narration.wav words.json 94 118 1.22 0.35 1.0 0.6`, VOICE_PITCH_ST=3.5,
  PYTHONUTF8=1, HF_HUB_OFFLINE=1. Slow section = "Junie sat down by the window" to the end. First try (section from
  "At roll call", speed 1.2) gave 187 wpm and 38.5 s: too slow, so the section was shortened.
- voice_check PASS: speech ends 36.60 s, 197 wpm (217 before the section, 163 in it), median pause 0.29 s, one 1.13 s
  gap before "Junie" (kept: the breath before the ending). Closing line 2.56 s raw and 2.56 s timed (not rushed).
  Pitch 121.2 Hz raw -> 145.5 Hz.
- listen.py on the timed file: every word found; differences are spellings only (twenty-one/21, Miss/Ms). It "heard"
  a stray "so" at 28.8 s: that stretch measures as silence after "window." fades, nothing spoken.
- Nobody has listened to it. `audio/class-photo/` is gitignored. First word at 0.30 s: trim in the mix.
- Script and voice: about 0.5 h against the 0.5 h line.
