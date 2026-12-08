# sunrise ("The Kids Sing The Sun Up"), render v5, 2026-12-08

**Final 59.1** = measured 57.4 x 0.7 + visual 63 x 0.3 (fresh-eyes sub-agent, stills only; no target sheet in the
studio, so the visual review judged against the written style rules, not side by side with the target).
History: pig-pet 72.8, sneezes 72.3, gnomes 69.0, sunrise 59.1. Goal 85: loop stays on.

## Measured
| Category | Score | This video vs target |
|---|---|---|
| camera | 32 | frame change median 1.39 vs 9.62; still frames 13 % vs 0 % (the trial's still camera) |
| detail | 37 | edge density 5.1 % vs 13.6 % (sky-heavy hill and ridge shots) |
| sound | 50 | silent hold 0.29 s vs 1.08 (end hold 9 frames: cut right on the earplugs joke, as an outside review asked) |
| arc | 54 | brightness x0.98 (target x0.74), warmth x0.94 (target x1.69): a sunrise story runs dark to bright, by design |
| narration | 59 | 210 wpm vs 188; pause median 0.22 s vs 0.36 (the recording, sped up x1.12) |
| colour | 63 | brightness 0.78, saturation 0.66, hue 0.47; mean luma 74 vs 101 (dark predawn act) |
| captions | 76 | 1.7 word changes/s vs 4.6 |
| pacing | 77 | mean shot 1.29 s vs 1.46; 46 cuts/min vs 40 |

Timing check (verify_final.py): every cut on its expected frame; speech ends 115.37 s, picture 115.67 s.

## Visual (fresh eyes, 63)
character 8, world 7, framing 7, angles 6, movement 5, staging 6, lighting 6, effects 5, captions/faces 7, overall 6.
- Empty sky and ridge inserts (RIDGE telephoto shots "lazy", "nothing", "thinner", "up1/up3"): no subject in frame.
- The choir-from-behind BACK shot repeats (sunup, upcomes, clears, sinks, didntmove...).
- The sun is a blown white-yellow disk in the gold shots; the sky glow clips to flat pink.
- One pink wash over most shots; subjects often unlit against a bright sky.
- Flagged: the trumpet puff covers the bandsman ("aren't singing"); Rusty's head fills the end of "slid";
  a dark foreground shape in "up2"; tight close-ups put the caption near the chin ("loud ones do", "loudly").

## zaiyh's notes (renders 1-3, all fixed)
Baker in the BAKERY sign; rooster in the door; alarm clock on a milk bottle; empty rooftops at 0:28; music cut to
silence at 0:54 and 1:02; the crowing rooster floating (the singing stone was never drawn: its `box()` sat inside a
comment); Rusty inside Wren; the lane crowd inside the house fronts; Blender hair reading bald (blenderHair: false).

## The stage-1 trial (zaiyh decides whether these become lessons)
- Still camera by default: camera 32, the lowest of any video (gnomes 57). It cost the most points.
- The sun as a visible meter: it worked as story (the reviewer read the arc), but its inserts are the empty frames.
- The costly-choice climax: no measured effect; the reviewer did not flag it.

## What to change next time
1. Every sky or sun insert gets a subject in front (a silhouette on the hill line, the choir along the ridge); keep the
   sun's core below the bloom clip (vfx/sun.ts glow) so it reads as a disk with a gradient.
2. Vary repeated coverage: no camera recipe (here BACK) more than 3 times in a row of beats; use high wides for crowds,
   three-quarter mediums for the choir.
3. Before the storyboard, list each set's built-in pieces with their coordinates (signs, doorstep bottles, house
   fronts, stones) and check actor, object and crowd positions against them.
4. Music: never cut the bed to silence under narration (-99 over 0.05 s); dip to about -12 over 0.8 s.
5. Never put a code comment at the end of a line a later edit may extend: here it hid the singing stone and twice
   broke make_story.py.
