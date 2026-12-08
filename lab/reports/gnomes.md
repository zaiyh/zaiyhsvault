# gnomes ("Don't Wake The Garden Gnomes"), render 2, 2026-12-07

**Final 69.0** = measured 68.1 x 0.7 + visual 71 x 0.3 (fresh-eyes sub-agent, stills only).
History: pig-pet 72.8, sneezes 72.3, gnomes 69.0. Goal 85: loop stays on.

## Measured
| Category | Score | This video vs target |
|---|---|---|
| detail | 47 | edge density 7.1 % vs 13.6 % |
| camera | 57 | frame change median 2.64 vs 9.62; still frames 3 % |
| arc | 61 | brightness x1.02 (target x0.74), warmth x1.32 (target x1.69) |
| sound | 61 | silent hold 0.61 s vs 1.08 (zaiyh asked for end hold 18 frames: cut right after the joke; deliberate) |
| colour | 73 | brightness 0.76, saturation 0.83, hue 0.59; warmth 1.26 vs 1.71 |
| pacing | 78 | mean shot 1.36 s vs 1.46; 44 cuts/min vs 40 |
| captions | 78 | 2.2 word changes/s vs 4.6 (zaiyh's 3-word phrases, by choice) |
| narration | 81 | 194 wpm vs 188; pause median 0.26 s vs 0.36 (the recording) |

Timing check (verify_final.py): every cut on its expected frame, hard stop at the last word.

## Visual (fresh eyes, 71)
character 8, world 7, framing 8, angles 7, movement 6, staging 7, lighting 8, effects 6, captions/faces 7, overall 7.
- Whip blur is heavy and frequent: sampled frames are full smears ("the mayor sang", "her name is", "Bram got a new").
- Empty frames: "bram's gnome" mostly sky, "it woke every" bare street, Grandma's kitchen wall bare.
- Effects too small: tomato splats tiny, the air-horn blast barely shows; night close-ups near murky.
- Captions over chins in the coda ("wobble", "two of us", "the wobbliest").

## zaiyh's notes on render 1 (fixed in render 2)
Warrior risers missing; Grandma inside the kitchen chair; fair close-ups too tight to read; wobbles not escalating.

## What to change next time
1. Whips: shorter and lighter, only on real reveals (story_kit whip default; check one mid-whip frame per whip).
2. Every frame filled: no sky-only close-ups, crowds or props in every street wide, dress interior walls (window, shelves, lamp).
3. Effects sized for 9:16 phones: tomato/splat bursts about 2x, a visible horn blast ring, brighter night fill.
4. Coda close-ups: chin above 62 % of the frame (captions sat on the mouths in the last three shots).
5. Arc: end darker and warmer than the start (brightness rose x1.02; the coda's golden hour needs lower exposure).
