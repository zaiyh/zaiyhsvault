# pig-pet: quality review (2026-12-06)

Video: `out/pig-pet_v3.mp4` (commit 675569b), 80.3 s, 60 shots, 1080x1920.

**Final score 72.8 / 100** (measured 73.6 x 0.7 + visual 71 x 0.3).
History: bikes 72.4, cars 75.9, knights v2 68.5, final-circle 53.7, final-circle v2 59.3, **pig-pet 72.8**.

## Timing (verify_final.py)
Every cut lands on its expected frame (offset 0). The sound ends on the last word, then a 1.08 s silent hold, the same as the target.

## Measured (qa_score.py score)
| Category | Score | Weight | This video vs target |
|---|---|---|---|
| detail | 50 | 10 | edge density 6.7 % vs 13.6 % |
| narration | 65 | 10 | 206 words/min vs 188; pause median 0.24 s vs 0.36 (the template's 1.12x speed-up, on purpose) |
| camera | 67 | 15 | frame-to-frame change median 3.12 vs 9.62 |
| captions | 77 | 10 | 1.7 word changes/s vs 4.6 (3-word phrases, template) |
| colour | 77 | 25 | brightness 0.82, saturation 0.83, hue 0.68; warmth 1.43 vs 1.71 |
| pacing | 79 | 15 | shot mean 1.28 s vs 1.46; 46 cuts/min vs 40 |
| arc | 82 | 10 | last third brightness x0.67 (target x0.74), warmth x1.31 (x1.69) |
| sound | 100 | 5 | hard stop matches |

## Visual review (done by the main agent, not a fresh sub-agent; the target sheet file was not on disk)
Evidence is from `out/pig-pet_qa/video_sheet.jpg` and frames 1560-1590.
1. Character style 9: blocky, flat colour, every named face distinct.
2. World style 7: textured brick and cobbles, haze outdoors; the party room is plain beside them.
3. Framing 7: a good mix, and the close-ups on dialogue work; some pig close-ups fill the frame with flat pink.
4. Camera angles 7: eye level throughout; the top-down on the puppy flood reads well.
5. Camera movement 7: whips on the scene changes; the push is gentle (measured 67).
6. Staging 7: the square and flood shots are full; the bedroom and bench shots are sparse.
7. Lighting 7: golden hour and the candle-lit night photo shots look good; some interiors are flat.
8. Effects 7: frosting, crumbs, hose spray and candles all read correctly.
9. Captions and faces 6: captions stay below faces, but for 0.5 s on "you have to" the frame is all the kid's hoodie, with no face.
10. Overall 7: reads as the same series.
Sum 71.

## Found after the user approved v3
- "eatit" (frames about 1562-1585): `pig_close` aims along the pig's facing line, and the kid stands on that line, so the hoodie fills the frame. Not fixed yet; the fix is to drop the kid from that shot.

## What to change next time
1. Close-ups along a facing line: keep the other actor out of the camera's line.
2. Read the set's builder before placing big props (the lamp post went through the bench).
3. Detail: put a textured, busy background behind every close-up.
4. Camera: push 0.3 and stronger moves at 9:16.
5. Captions: the 3-word phrases cost about 2 points. That is zaiyh's choice; ask before changing it.
