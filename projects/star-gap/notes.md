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

## V2 (2026-12-14): the draft cut, A1-A116 (140.5 s)
- zaiyh said "Yes" to starting V2 after V1 was sent.
- v2_shots.lua (A14-A116) after v1_shots.lua; CUTS on the voice's word starts from cuts_from_words.py (first 3 words of each
  shots.md row matched in order; 2 words matched "the Gap." in the wrong line). v2_cuts.txt for video_check.
- New sets in the driver: mayor (bedroom floor 31.4; its front wall FilmFlat goes out when the lens is behind it),
  underday (the day mood), homeday (HOME with MorningSun on). New props: Ladder, Net2, Comet3-6, Dust, Trash, Baby.
- Story state every frame: tally marks (31 unless the shot counts), the river brown from A50 on, the ceiling up until A94.
- Restaged after the mid-frame sheets: OSCam found no lens in the HOME corners (window, chalk wall) -> hand-set lenses
  there; the Gap POV from below is blocked by a deck beam over the hole (BeamZ at x 0), so A112 is filmed in the
  bedroom; pony riding read as a tangle of legs -> she leads the pony; the door-bolt insert read as a flat wall -> a
  closer angle on the door. Draft stand-ins: no ballroom set (A55 lawn dance), no trumpet prop, no bucket.
- Pass-through scan 0 to fix (kid moved off the Gap's trash sacks; mayor lunges with bend, not a tilt, at the rail).

- 2026-12-14 (V2 feedback, props were coloured blocks): clock tower rebuilt (library/sets/clock_tower/build.luau, old in ServerStorage.TowerOld); star, flash and comet rebuilt (build/props.luau + build_shots.py, PROPS_V 5); 633 windows, 154 lanterns, 341 bulbs dressed with library/sets/dress_lights/dress.luau, window glow set to rgb(150,88,40). Place saved (v421).

## Final (2026-12-14)
- Video: renders/star-gap/Star Gap v3b (phone).mp4 (in the vault). Full-quality master: out/Star Gap v3b.mp4 on the PC only (221 MB, over GitHub's 100 MB limit).
- Thumbnail: renders/star-gap/Star Gap thumbnail.jpg (no words, zaiyh). Title: Stars Fall On The Rich.
- zaiyh's verdict: "a step in the right direction, just still not as good". Old Souls feels a lot sharper and more inviting.
  Someone will compare this video with Old Souls (reference videos/old-souls.mp4) side by side to close the quality gap.
- Measured gap at the end: sharpness 0.71x Old Souls, brightness 0.70x, dark area 31% vs 18% (look_check, mid-frames).
  +0.4 EV test: brightness 0.87x, dark area 23%, sharpness 0.78x (renders/star-gap/lighting_before_after.jpg, not used).

## Fix round (2026-12-14 afternoon): too dark, grainy, glitchy
- Research: lab/star-gap-fix-research.md. Test sheets: renders/star-gap/fixtest_brightness_aim.jpg, fixtest_edges.jpg.
- zaiyh picked "STRONG ON CHARACTER" (fill 5 studs in front of the subject, range 9, brightness >= 2) and 1x smoothing.
- Grade: REC_GAIN=1.0 REC_GMID=1.0 (REC_BP=0.06 REC_GAMMA=0.3 as before); sets keep full ambient (build_shots.py).
- PC: NVIDIA DSR 2.25x DL on, desktop 2880x1620, texture filtering High quality; Studio maximized -> viewport 2412x1185.
  Capture is ~4 s a frame at this size (was 1.3 s): full video ~4.8 h at REC_SS=1.0.
- Glitches: shot t0 snapped to the frame grid (build_shots.py), studio_rec.py settle() after a set change, laugh 2 Hz,
  cut_scan.py checks every cut. Star burst attack (v1_shots.lua burst) waits for plan_yes (shot code lock).
- Studio id changed after a restart: studio_rec.py reads REC_STUDIO (default the current id).

- 2026-12-14: uploaded to YouTube by zaiyh. zaiyh approved the re-cut plan (recut_plan.md) as the model; no V3 re-record.

