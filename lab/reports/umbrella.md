# QA report — umbrella.mp4

Measured style score: **80.4 / 100** (statistics only; the visual review is added separately).

| Category | Score | Weight | This video vs target |
|---|---|---|---|
| sound | 67 | 5 | silent hold 0.68 s vs 1.08; level just before the stop -21 dBFS (a hard stop is above -40) |
| colour | 74 | 25 | brightness 0.76, saturation 0.86, hue 0.59 (1 = same spread); mean luma 101 vs 101, warmth 1.10 vs 1.71 |
| camera | 78 | 15 | frame-to-frame change median 4.54 vs 9.62; nearly still frames 0 % vs 0 % |
| detail | 80 | 10 | edge density 12.7 % vs 13.6 % |
| arc | 80 | 10 | last third vs first third: brightness x0.88 (target x0.74), warmth x1.49 (target x1.69) |
| pacing | 84 | 15 | shot length mean 1.64 s vs 1.46, median 1.32 vs 1.30; 36 cuts/min vs 40 |
| narration | 90 | 10 | 183 words/min vs 188; pause median 0.40 s vs 0.36 |
| captions | 93 | 10 | centre x 0.500 vs 0.500, baseline 0.709 vs 0.709, height 0.068 vs 0.068, on screen 100 % vs 100 %, 2.9 word changes/s vs 4.6 |

## Where to improve (weakest first)

- **sound** (67): The mix must stop dead at the last word with about one second of silent picture (endHoldFrames 32).
- **colour** (74): Compare the storyboard with the target sheet look by look. Adjust the looks used (lookOverrides or the preset): exposure and fill for brightness, grade saturation, sky and fog colour for hue.
- **camera** (78): Too many still frames = shots without a push-in: give every shot a creep-in. Too much motion = moves too fast or shake too long.
- **detail** (80): Too little edge density = surfaces too plain or shots too wide and empty: add crowds, props, relief materials. Too much = textures too contrasty.
- **arc** (80): The target goes from bright and cool to dark and warm. Order the looks that way: day, then dusk, then night.
- **pacing** (84): Change where shots start: one per sentence, extra cuts on clause starts and punchline words; long shots only in the big event.


## Visual review (Claude's own, 0-10 each; no separate reviewer was run)
1 Character style 8 (blocky, readable, new raincoat/hair read well) · 2 World 7 (textured street, storm haze) ·
3 Framing 7 · 4 Angles 7 (low angles on Bo, high on the empty street) · 5 Movement 6 (push-ins gentle) ·
6 Staging 7 (crowds and dressing; the reverse close-ups are cluttered) · 7 Lighting 7 (storm and gold work; gold needed a front key) ·
8 Effects 7 (rain, wind streaks, sky umbrellas) · 9 Captions and faces 7 · 10 Overall 7. Visual 70.
Final 77.3 (measured 80.4 x 0.7 + 70 x 0.3). King's Taster was 64.7.

## What to change next time
See lab/lessons.md, "From umbrella".
