# Raffle (`raffle`): notes

Started 2026-12-25. One of a batch of three ~35 s videos (raffle, blue-door, class-photo) that zaiyh asked to take to
an approved shot plan on paper while Roblox Studio is busy with Streetlight and Memory Shop.

## Decisions so far
- Length: about 35 s (zaiyh: "let's do about 35 seconds") = about 120 words, at least 32 shots.
- Idea picked by zaiyh from five pitches: "Do 1, 2 and 4. Script the raffle, blue door and class photo; leave the other two". See `idea.txt`.
- Script draft 2 (second pass done, script_check clean on rhythm and uniqueness): 121 words = 0:35. Title offered first: "Never Win The Town Raffle 🎟️".
- Sent to zaiyh for `script_yes` on 2026-12-25 with title options, hooks, the 10/10 table and the one round of questions. APPROVED 2026-12-25 (`script_yes` in gates.json).
- Story changes from the pitch, flagged to zaiyh: the boy is new in town (why he misreads the rule); he drops the winning ticket in Mrs. Pike's basket instead of swapping tickets; the river takes one street a year instead of one flood; he ends on the roof having not told Mum, instead of holding her ticket.

## Hours (plan from lessons point 1, scaled to 35 s)
Script and voice 0.5 h, sets and look 1 h, shot plan 0.5 h, first scene 0.5 h, storyboard 0.5 h, recording 0.6 h,
final 0.5 h. Total about 4.1 h. Spent so far: script, about 0.25 h (a third of the batch's 0.75 h).

## Voice take 1 (2026-12-25)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, a delivery tag on every line, 425 credits.
  [ElevenLabs flow](https://elevenlabs.io/app/flows/BUjjLkgbaAnJD3Y6Xvup). Raw 43.5 s, 167 wpm, 121/121 words
  ("River view," interpolated by align.py: the model hears one word, "riverview").
- `slow_section.py raw.wav words_v1.json narration.wav words.json 92 120 1.18 0.35 1.0 0.6`, VOICE_PITCH_ST=3.5,
  PYTHONUTF8=1, HF_HUB_OFFLINE=1. Slow section = "It takes one street a year" to the end.
- voice_check PASS: speech ends 36.51 s, 200 wpm (219 before the section, 170 in it), median pause 0.30 s.
  Pitch 118.5 Hz raw -> 142.9 Hz (Memory Shop 145.5, Streetlight 140, Old Souls ~186).
- listen.py on the timed file: every word found; differences are spellings only (mum/mom). It also "heard" a stray
  "1" after the last word: the level there is the tail of "Mum." fading into silence, nothing spoken.
- Nobody has listened to it. `audio/raffle/` is gitignored. First word at 0.30 s: trim in the mix.
- Script and voice: about 0.5 h against the 0.5 h line.
