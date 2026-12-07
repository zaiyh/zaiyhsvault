# Sneezes Change The Weather: QA report (2026-12-07)

**Final score 72.3 / 100** (measured 76.7 x 0.7 + visual 62 x 0.3).
History: cars 75.9, knights v2 68.5, final-circle 53.7, final-circle v2 59.3, pig-pet 72.8, **sneezes 72.3**.
zaiyh's verdict: "pretty good"; the supporting characters' sneezes were too loud (fixed: -8 dB, out/sneezes_v2.mp4).

## Timing (verify_final.py)
146/146 caption switches detected (144 exact), no captionless frame; every cut on its frame; silent hold 1.08 s.

## Measured (qa_score.py score)
| Category | Score | This video vs target |
|---|---|---|
| detail | 56 | edge density 7.7 % vs 13.6 % |
| arc | 74 | brightness x0.66 (target x0.74), warmth x1.09 (target x1.69) |
| colour | 75 | mean luma 83 vs 101, warmth 0.99 vs 1.71 |
| captions | 78 | 2.0 word changes/s vs 4.6 |
| camera | 79 | frame change median 4.82 vs 9.62 |
| pacing | 79 | shot mean 1.38 s vs 1.46 |
| narration | 85 | 178 wpm vs 188 (the recording) |
| sound | 100 | |

## Visual review (fresh sub-agent; no target sheet on disk, it used profile.json)
Character 8, world 7, framing 6, angles 6, movement 5 (stills only), staging 6, lighting 6, effects 5, captions/faces 7,
overall 6 = 62. Evidence in brief: blue-sky patch blown to a white disk; "closed it" / "a hole in the" near black;
storm close-ups washed grey; few true wides; held shots look static; low angles on Jett in non-threat beats;
Grandpa's room plain.

## What to change next time
1. Others' repeated one-shot sounds at -8 dB; only the hero's near the voice.
2. Sky effects (patch, hole) saturated blue under the bloom threshold, face lit beneath.
3. No near-black frames: light and frame the subject of a sky reveal.
4. FACEKEY and less haze in weather close-ups.
5. More wides (4-5 per video) and a stronger default push-in (~0.2).
