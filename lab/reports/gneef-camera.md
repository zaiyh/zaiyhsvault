# How Gneef's camera moves (10 newest Shorts, studied 2026-12-29)

Asked for by zaiyh: "study how the camera slowly moves around the scenes instead of being still", "Watch 10 of his videos in full", "Make sure u can see the camera movement per scene".
**How:** each Short was stepped through from start to end at 15 pictures a second in the built-in browser. The first, middle and last picture of every shot were looked at side by side, and the camera's
own movement was measured (blocks tracked between pictures; a walking person does not count). 994 shots; 685 could be measured well, the rest are fast, dark or full of moving people, and were only looked at.
Videos: The Last Note, Gigantic, The Hand, Daily Mission, The Big Claw, Kevin Is Normal, The Fat Man, Wheel Of Mystery, The Divider, The Background Man.
No pictures of his are kept here. Technique only; never his story, people or places.

| | Gneef, 10 Shorts | My Dad Is The Monster (final) |
|---|---|---|
| Still shots (camera under 2% of the frame a second) | 1% | 11% (5 of 47) |
| Slide sideways more than 3% | 57% | 15% |
| Rise or drop more than 3% | 45% | 2% |
| Turn (roll) more than 2 degrees | 59% | not compared |
| Pull back more than 5% | 11% | not compared |
| Only a zoom in or out | 23% | 36% |
| Middle speed, % of the frame a second | 14.7 (slowest tenth 6) | 5.1 |
| Middle shot length | 1.4 s | 1.0 s |

**What he does, by kind of shot (seen on the pictures)**
1. Someone talking: a creep in AND a slide or small arc, so the wall behind them drifts. The face stays where it is.
2. Sign, clock, note, photo: a plain slow creep in, centred, 15-45% closer by the end.
3. Wide of a place or a crowd: a glide sideways, often with something near the lens passing by (post, tree, shoulder).
4. Tall or huge thing: the lens climbs or drops along it.
5. Someone walking or running: the lens goes with them.
6. A turn in the story: a pull back, or a swing from the face to the thing.
7. Speed is even from the first picture to the last (half the way at 55% of the move). No soft start, no stop before the cut.
8. Neighbouring shots move in different directions.

**Why ours looked still:** every shot of Pie's first clip used one helper that only pushes straight in. Sideways travel was 0-2.6% in all twelve.
**Now:** `glide(p, l, t, frames, closer, arc, climb)` in `projects/pie/studio/opening.luau`; the chosen framing is the middle of the move. Check with `scripts/roblox/cam_motion.py <frames or video>`.
Limit: the numbers say how much the picture moves, not whether the move is good. Look at first, middle and last still: an arc the wrong way hid Mr. Finch and the boy's sad face.

## His run (added 2026-12-29)
zaiyh: "all of his animations in general have the same walking animations and the same running animations [...] his are a lot more fluid than ours." Two runs read frame by frame at 30 fps: The Hand 66.2 s (the boy, "I ran outside") and The Big Claw 31.4 s (Mum running in).
- One left-right cycle is about 20-22 frames, so a step is about 0.35 s. The big poses are **held** 3-5 frames and the legs snap through the middle. It is not an even swing.
- Body leans in 15-20 degrees the whole way, drops on the landing and rises between.
- The back leg kicks up almost level behind; the front leg reaches only 30-40 degrees (Mum: about 50 each way).
- Arms swing far, against the legs, a frame or two late. Chest twists with them. Head keeps looking ahead.
- The ground passes fast and the lens travels along.

**Ours: `R.run` in `projects/pie/studio/Rig.luau`.** Same poses and holds, but a cycle of 12 frames, quicker than his, because the shot is only 1.05 s and must show more than one stride. 16 studs a second for a full-size body. Before: 3.6 studs a second with even swings, feet sliding. Not in `Moves.lua` yet: it goes there if zaiyh likes it.
His walk has not been studied this way yet.
