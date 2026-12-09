# Liars vs Old Souls — comparison (2026-12-09)

Compared zaiyh's video **Liars** (`liars-blue_blender_phone.mp4`, 720x1280, 110 s) with the
reference short **Old Souls** (a 360x640 YouTube download, 172 s, AV1 transcoded to H.264 before measuring).
Measured with `scripts/qa_score.py` (Old Souls profiled as the target), then a visual check of contact sheets.

**Measured style score: 63.8 / 100** (statistics only, no visual score added).

| Category | Score | Liars vs Old Souls |
|---|---|---|
| detail | 31 | edge density 3.3 % vs 7.6 % |
| sound | 42 | silent hold 0.00 s vs 0.10; level before the stop -41 dBFS (fades out, no hard stop) |
| captions | 46 | height 0.073 vs 0.044 of frame; 2.5 word changes/s vs 8.3; baseline 0.710 vs 0.695 |
| camera | 66 | frame-to-frame change median 2.09 vs 5.50; still frames 6 % vs 1 % |
| colour | 71 | brightness 0.66, saturation 0.72, hue 0.75 spread match; luma 104 vs 106, warmth 1.83 vs 1.84 |
| arc | 78 | last third vs first: brightness x0.89 (target x1.04), warmth x0.87 (target x0.76) |
| pacing | 81 | shot mean 1.34 s vs 1.07, median 1.28 vs 1.03; 44 cuts/min vs 56 |

Caveat: Old Souls is only 360p, so the detail and caption numbers are approximate.

## What the frames show
- **Captions:** Old Souls shows one small white word at a time; Liars shows 2-3 word phrases in bigger text.
- **Sets:** Old Souls hops between busy, specific places (hospital nursery, space, mission control, lab) full of
  signs, screens, name plates and sparkles. Liars' rooms are softer and emptier.
- **Camera / effects:** Old Souls is almost never still and adds floating bubbles, sparkles and tears.
  Liars' opening holds on Grandma about 1.75 s with only a slow push-in.
- **Ending:** Old Souls stops dead on the last word; Liars fades out.
- **Liars strengths:** expressive faces (smug, sick, shocked), a working whip pan, a strong town-hall crowd establishing shot.

## Fastest wins for the next video
1. One word per caption, smaller text.
2. Open with a quick punch-in / shake instead of a slow push.
3. Dress every set with props, signs and small particle effects.
4. Cut the sound hard on the last word, then about 1 s of silent picture.
