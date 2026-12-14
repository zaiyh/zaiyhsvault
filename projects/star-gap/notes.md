# star-gap: Stars Fall On The Rich

- 2026-12-13: zaiyh's own concept (the rich live in Upper Town on stilts over the poor; a wish takes luck from whoever
  is closest). Asked for a shorter video at first (1:30), then allowed up to 3 min for clarity; script is 470 words = 2:18.
- zaiyh's notes: first 3 seconds must hook with a concrete picture (not vague lines); last two stories were rushed
  and hard to follow (keep one rule, few characters, ending with room); "needs crazy visuals".
- Script approved 2026-12-13 ("I approve it. It looks awesome"). Title: Stars Fall On The Rich (proposed).
- Shot list v1: shots.md (116 shots, 4 sets). Due 2026-12-14.
- Waiting on: zaiyh's ElevenLabs voice-over.
- Voice LOCKED 2026-12-14 as C2 (zaiyh first said "A it is", then: "I meant the new voice, Stargap Voice C2"): VOICE_PITCH_ST=3.5 (160 Hz), ElevenLabs Adam - Dominant, Firm v4 (2026-12-14T01_17_32),
  raw 180 s / 157 wpm / 125 Hz, 470 words aligned (3 interpolated: Thirty-one x3). A (no pitch), B (Old Souls
  pitch 183 Hz and C1 (+2 st) were not picked). `slow_section.py raw words_v1.json narration.wav words.json
  362 428 1.25 0.35 0.99 0.6` -> 139.3 s, 203 wpm, reveal ("I looked at the chalk" to "For a pony.") 157 wpm,
  voice_check no problems. Audio in audio/ (gitignored); words.json committed.
- Music: zaiyh's "In this town - Dreamcore (Roblox Nostalgia)" wav (Downloads\roblox short soundtrack). Licence/source asked.

## V1 (2026-12-14): sent to zaiyh, waiting for his check
- Cast: projects/star-gap/studio/build/cast.luau -> SS.SG_Cast (Kid, Dad, Daughter, Mayor, RichMan, Butler, Gardener, L1-L3).
- Props: build/props.luau -> SS.SG_Props (Star, Burst, Net, Broom, Pony); the driver adds Comet, Twinkles and BlindEyes.
- Shots: v1_shots.lua (A1-A13, cuts on word starts, 11.6 s) -> build_shots.py -> Shots.lua. Record with REC_BP=0.06 REC_GAMMA=0.3 REC_SS=1.0 --tiles --force.
- Gates: video_check PASS (0% frozen, 0 pops, motion 82% of OS); overlap/LENS 0 to fix. The look numbers are a guide only (parent's ruling).
- Learned: hand-set dolly() lenses must never stop (half eased, half linear) and need a handheld drift, or the ends of shots read as frozen.
  Moves of 1-4 studs at 50 studs away read as static. A star falling from outside the frame never reads.
- Not done yet: the purple bar in the street reveal (not used in V1); the A5 grey eyes are small patches over the brows (a stand-in).
