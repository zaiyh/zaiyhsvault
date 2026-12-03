# QA report — kings-taster.mp4

Measured style score: **64.5 / 100** (statistics only; the visual review is added separately).

| Category | Score | Weight | This video vs target |
|---|---|---|---|
| arc | 39 | 10 | last third vs first third: brightness x1.11 (target x0.74), warmth x0.85 (target x1.69) |
| detail | 43 | 10 | edge density 11.5 % vs 13.6 % |
| camera | 54 | 15 | frame-to-frame change median 2.49 vs 9.62; nearly still frames 2 % vs 0 % |
| colour | 58 | 25 | brightness 0.65, saturation 0.69, hue 0.41 (1 = same spread); mean luma 97 vs 101, warmth 1.66 vs 1.71 |
| pacing | 75 | 15 | shot length mean 1.75 s vs 1.46, median 1.65 vs 1.30; 34 cuts/min vs 40 |
| narration | 81 | 10 | 182 words/min vs 188; pause median 0.46 s vs 0.36 |
| captions | 93 | 10 | centre x 0.500 vs 0.500, baseline 0.709 vs 0.709, height 0.068 vs 0.068, on screen 100 % vs 100 %, 2.9 word changes/s vs 4.6 |
| sound | 100 | 5 | silent hold 1.08 s vs 1.08; level just before the stop -18 dBFS (a hard stop is above -40) |

## Where to improve (weakest first)

- **arc** (39): The target goes from bright and cool to dark and warm. Order the looks that way: day, then dusk, then night.
- **detail** (43): Too little edge density = surfaces too plain or shots too wide and empty: add crowds, props, relief materials. Too much = textures too contrasty.
- **camera** (54): Too many still frames = shots without a push-in: give every shot a creep-in. Too much motion = moves too fast or shake too long.
- **colour** (58): Compare the storyboard with the target sheet look by look. Adjust the looks used (lookOverrides or the preset): exposure and fill for brightness, grade saturation, sky and fog colour for hue.
- **pacing** (75): Change where shots start: one per sentence, extra cuts on clause starts and punchline words; long shots only in the big event.
- **narration** (81): Ask the narrator for the target pace (about 188 words per minute) with short pauses.
