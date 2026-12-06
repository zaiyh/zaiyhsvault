# final-circle: QA report (2026-12-05)

Render: `out/final-circle.mp4` (65.75 s, 1972 frames, 45 shots). Timing check: every cut on its expected frame;
silent hold 1.04 s.

**Final 53.7** = measured 54.0 x 0.7 + visual 53 x 0.3. History: bikes 72.4, cars 75.9, knights v2 68.5.

## Measured (qa_score.py score)
| Category | Score | Weight | This video vs target |
|---|---|---|---|
| detail | 8 | 10 | edge density 3.1 % vs 13.6 % |
| camera | 24 | 15 | frame-to-frame change median 1.33 vs 9.62; nearly still frames 24 % vs 0 % |
| arc | 35 | 10 | last third vs first: brightness x1.19 (target x0.74), warmth x1.00 (target x1.69) |
| colour | 56 | 25 | mean luma 86 vs 101, warmth 0.75 vs 1.71 |
| narration | 60 | 10 | 212 wpm vs 188 (template speed-up 1.12), pauses 0.24 vs 0.36 |
| captions | 79 | 10 | caption height 0.086 vs 0.068 |
| pacing | 90 | 15 | mean shot 1.46 s vs 1.46 |
| sound | 97 | 5 | silent hold 1.04 s vs 1.08 |

## Visual review (by Claude itself: no fresh-eyes sub-agent was started; no target sheet in this studio)
| # | Item | Score | Evidence |
|---|---|---|---|
| 1 | Character style | 7 | skeleton, gold Blaze and the kid read clearly; flat colours, drawn faces |
| 2 | World style | 4 | forestPath is flat green blocks under a violet tint; little texture or haze depth |
| 3 | Framing | 5 | runs of near-identical Blaze close-ups ("stared ... long time", "games said Blaze") |
| 4 | Angles | 6 | eye level throughout, one good aerial; few high or low angles |
| 5 | Camera movement | 4 | close-ups barely move (12 % push cap), no snap zooms; 24 % of frames nearly still |
| 6 | Staging | 4 | two players on bare grass; empty frames behind them for most of the circle |
| 7 | Lighting and colour | 5 | one daylight look all video; the zone tint cools and flattens it; no golden coda |
| 8 | Effects | 6 | zone, zap, health bar and fireworks read; fireworks are small blobs |
| 9 | Captions and faces | 7 | captions sit on torsos, faces clear; expressions change on the words |
| 10 | Overall | 5 | same characters and edit rhythm, but flatter and calmer than the series |

## v2 (improvement pass, same day): final 59.3 = measured 59.8 x 0.7 + visual 58 x 0.3
Energy pass (story_kit `snap`/`energy`, close-up push cap 0.2, handheld 0.5), circle dressed with rocks, crates, loot
and leftover wooden builds, GOLDEN_HOUR for the win and the lobby. Camera 24 -> 38, arc 35 -> 57, captions 79 -> 90,
colour 56 -> 58; detail stayed 6-8 (the dressing only shows in wide shots; close-ups dominate). Visual: movement 5,
staging 5, lighting 7 (others as v1). Music: zaiyh's "Fallen Down but more comforting" cover, full track from the
start, 7 dB under the voice, muxed onto the v2 render (`out/final-circle_v2.mp4`).

## What to change next time
1. **Energy pass on every shot** (knights did it, this one did not): snap zooms and small shakes; close-ups need a
   real creep (raise story_kit's 12 % close-up push cap to about 20 %) and `hh` 0.5+. Camera 24 -> knights' 59.
2. **Dense sets for open-field stories:** forestPath gives edge density 3 %. Dress the circle with props (rocks,
   crates, fences, loot) or pick a textured set; add `groundRelief` where it is plain grass.
3. **Colour arc:** go from bright to warm. The win and the lobby should be GOLDEN_HOUR (with the umbrella key fix).
4. **Fewer repeated close-ups:** never three Blaze close-ups from the same angle in a row; alternate OTS and two-shots.
5. **Narration pace** 212 wpm costs points against the target's 188; the template's 1.12 speed-up is zaiyh's choice,
   so this is accepted, not a fault.
