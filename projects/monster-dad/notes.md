# My Dad Is The Monster (`monster-dad`): notes

## Voice take 1 (2026-12-28)
- Adam - Dominant, Firm (pNInz6obpgDQGcFmaJgB), eleven_v4, 1 take, a delivery tag on every line, 551 credits. Flow NzmLHGm9Xm5Z8bDMnI95. Raw 58.0 s, 164 wpm, 158 of 158 words found.
- `VOICE_PITCH_ST=3.5 slow_section.py raw.wav words_v1.json narration.wav words.json 131 157 1.26 0.35 1.0 0.5` (slow part = "It turned" to the end). 1.10 and 1.18 were tried too: 50.8 s and 48.0 s, too long for his 50 s limit with an end hold.
- voice_check PASS: speech ends 45.72 s, 209 wpm. listen.py: every word found ("Mum" heard as "mom"). Nobody has listened to it by ear.

## Plan
- Rows in `studio/mkplan.py`, then `scripts/plan_count.py projects/monster-dad/shots.md projects/monster-dad/words.json --write`. First version had 45 shots; seven were under 0.6 s and were merged or re-split.
- s15 "Boom." is 0.53 s: allowed, it is his sound-word kind of hit.
