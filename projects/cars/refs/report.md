# QA report — cars.mp4

Measured style score: **78.5 / 100** (statistics only; the visual review is added separately).

| Category | Score | Weight | This video vs target |
|---|---|---|---|
| detail | 37 | 10 | edge density 5.6 % vs 13.6 % |
| camera | 60 | 15 | frame-to-frame change median 2.69 vs 9.62; nearly still frames 4 % vs 0 % |
| colour | 77 | 25 | brightness 0.82, saturation 0.86, hue 0.61 (1 = same spread); mean luma 93 vs 101, warmth 1.44 vs 1.71 |
| pacing | 88 | 15 | shot length mean 1.47 s vs 1.46, median 1.47 vs 1.30; 40 cuts/min vs 40 |
| arc | 92 | 10 | last third vs first third: brightness x0.69 (target x0.74), warmth x1.61 (target x1.69) |
| captions | 96 | 10 | centre x 0.500 vs 0.500, baseline 0.709 vs 0.709, height 0.069 vs 0.068, on screen 100 % vs 100 %, 4.0 word changes/s vs 4.6 |
| narration | 96 | 10 | 187 words/min vs 188; pause median 0.38 s vs 0.36 |
| sound | 99 | 5 | silent hold 1.07 s vs 1.08; level just before the stop -20 dBFS (a hard stop is above -40) |

## Where to improve (weakest first)

- **detail** (37): Too little edge density = surfaces too plain or shots too wide and empty: add crowds, props, relief materials. Too much = textures too contrasty.
- **camera** (60): Too many still frames = shots without a push-in: give every shot a creep-in. Too much motion = moves too fast or shake too long.
- **colour** (77): Compare the storyboard with the target sheet look by look. Adjust the looks used (lookOverrides or the preset): exposure and fill for brightness, grade saturation, sky and fog colour for hue.
