# Candles (`candles`): notes

Started 2026-12-26 while Roblox Studio is busy with Memory Shop. Three-approval workflow: story, look, finished video.

- Picked for zaiyh: he answered "Sounds good" and then "Just pick a random script" to four drafts ([ideas](../../workflow/story-ideas-2026-12-26.md)). The words are exactly the ones he read.
- **Approval 1, story: "Yes" (2026-12-26)** to script, title and shot plan, with "Mine." added.
- 126 words with "Mine." (zaiyh's yes). Title offered first: "Never Count Your Birthday Candles 🎂".
- Feeling: cosy, then a small cold drop.
- Riskiest piece: the holes and the blue candle must read on a phone. Tested 2026-12-26: they do, in plain test pictures ([cake-test.jpg](cake-test.jpg)); not yet seen in Studio.
- Rebuild the plan: `studio/paper_times.py` (only until there is a voice), `studio/mkplan.py`, `scripts/plan_count.py projects/candles/shots.md projects/candles/words.json --write`,
  `studio/finish.py`, `scripts/plan_page.py candles`.
- Independent reviewer, on paper: round 1 FAIL 55 (3 critical, 9 major, 9 minor), all answered; round 2 FAIL 74 with one fault left (lens too low over the cake in s1, s29, s36), fixed the
  same day and NOT reviewed again. Its script scores: hook 9, question 8, simple 9, developments 9, clues 9, stakes 8, twist 8, ending 9, no line to cut 9, sounds like a person 9.
- Hours (old budget table, scaled to 37 s): voice 0.3, sets and look gate 1, cast and animation 0.5, V1 0.5, other scenes and checks 0.6, post 0.3. About 3.2 h of work after his yes, once Studio is free.

## Voice (2026-12-26)
- "Adam - Dominant, Firm", eleven_v4, one take, a delivery tag on every line. Raw 157 words a minute, 126 of 126 words found.
- `VOICE_PITCH_ST=3.5 slow_section.py audio/candles/raw.wav projects/candles/words_v1.json <out> <json> 81 125 1.25 0.35 1.05 0.6`, then `studio/hold.py` (0.4 s more after "Mine.").
- Result 39.5 s, 193 words a minute, median pause 0.29 s, voice_check: no problems. Pitch 127 Hz before, 151 Hz after (Old Souls about 186).
- `listen.py`: every word found; the recogniser is unsure of "Mum" (it writes "mom") and of a few short words. Nobody has listened to it by ear.
- Two shots came out under 0.6 s on the real voice (s11, s16), so "and she" moved to s11 and "every" to s16. Same pictures.

## Props (2026-12-26, `scripts/blender/props/ca_*.py`, built into `library/props/ca_*`)
- Shared colours, the 41 spots and the half ball are in `candles_kit.py`. Candles, stubs and flames are single props: the set script puts them at `candles_kit.spots()`.
- Moving parts: `ca_box` lid, front (hinge) and bow; `ca_party` holds hat, blower, jelly and rosette as four parts. The words on the box label (MUM, FOR TOMORROW), the tray card (4 DAYS OLD),
  the rosette (93), the banner and the BAKER sign are Studio text, not in the props. `ca_step` is the 1.2 step.
- `studio/cake_test.py` draws the test pictures from the plan's own lenses. Changed because of them: tissue foot inside the top ring, table 2.0, the stub lands on the board clear of MUM.

## Sound (2026-12-26, first pass, before any picture)
- `make_sounds.py` (cues follow the cuts) and `studio/mix.sh`; one song, phone check PASS, music 9.0 / 12.6 / 10.4 / 9.7 / 10.5 dB under the voice in five parts (`studio/mix_parts.py`).
- Four new sounds: `candles_blow`, `family_sing`, `baby_giggle`, `party_blower`. Picked by measurement; nobody has heard them. In `family_sing` the words can be made out, so it sits low.
- Every cue is set again to the real action once its scene is staged.

## Left, once Studio is free
1. Its own place; import the ca_ props (`push_glb.py`), then the three sets of sets.md: dining room, kitchen, baker's street (from `library/sets/wickham`).
2. Look gate (stage 3), then cast and faces (cast.md), then V1: the first scene plus a still of every set and main character = approval 2.
