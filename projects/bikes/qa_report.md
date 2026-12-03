# QA report — bikes.mp4

Measured style score: **73.4 / 100** (statistics only; the visual review is added separately).

| Category | Score | Weight | This video vs target |
|---|---|---|---|
| detail | 47 | 10 | edge density 6.2 % vs 13.6 % |
| camera | 50 | 15 | frame-to-frame change median 1.68 vs 9.62; nearly still frames 7 % vs 0 % |
| arc | 70 | 10 | last third vs first third: brightness x0.84 (target x0.74), warmth x1.03 (target x1.69) |
| colour | 76 | 25 | brightness 0.78, saturation 0.89, hue 0.61 (1 = same spread); mean luma 98 vs 101, warmth 1.30 vs 1.71 |
| pacing | 81 | 15 | shot length mean 1.68 s vs 1.46, median 1.58 vs 1.30; 35 cuts/min vs 40 |
| narration | 88 | 10 | 187 words/min vs 188; pause median 0.44 s vs 0.36 |
| captions | 94 | 10 | centre x 0.500 vs 0.500, baseline 0.709 vs 0.709, height 0.068 vs 0.068, on screen 100 % vs 100 %, 3.1 word changes/s vs 4.6 |
| sound | 99 | 5 | silent hold 1.07 s vs 1.08; level just before the stop -20 dBFS (a hard stop is above -40) |

## Where to improve (weakest first)

- **detail** (47): Too little edge density = surfaces too plain or shots too wide and empty: add crowds, props, relief materials. Too much = textures too contrasty.
- **camera** (50): Too many still frames = shots without a push-in: give every shot a creep-in. Too much motion = moves too fast or shake too long.
- **arc** (70): The target goes from bright and cool to dark and warm. Order the looks that way: day, then dusk, then night.
- **colour** (76): Compare the storyboard with the target sheet look by look. Adjust the looks used (lookOverrides or the preset): exposure and fill for brightness, grade saturation, sky and fog colour for hue.
- **pacing** (81): Change where shots start: one per sentence, extra cuts on clause starts and punchline words; long shots only in the big event.
