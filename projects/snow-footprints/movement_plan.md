# snow-footprints v2: walking and action plan (for zaiyh's review, 2026-12-09; nothing rendered yet)

zaiyh on v1: "Nobody's walking at all. Characters need to be walking and doing something. Refer to the reference video
to see how they handle walking scenes and the characters moving from scene to scene."
Also: Pike holds the magnifying glass (25 "crawled down our steps with his magnifying glass", 26 "Star tread").

## Why v1 has no walking
Shots marked `walk` (4, 8, 47, 60, 62, 63, 70, 86-88, 100) only got the walk *pose*: the Blender renderer moves a
character only when the story gives it a path, and the snow-footprints generator never gave one. Props (shovel,
magnifier, loaves, jar) sit on the ground; nobody holds anything.

## How Old Souls does it (frames looked at: 56-60 s, 103-107 s, 125-131 s)
1. **Walk toward the camera while the camera backs away** ("Dad ... walked me away"): two people side by side, full
   figure, legs swinging wide, the building sliding behind them. The camera leads them for the whole line.
2. **Moving between places = walking through a doorway** ("I walked into his office"): the camera sits inside the new
   room looking at the door; the character steps through it toward the lens. The next shot is already in the new place.
3. **Getting up and coming at the camera** ("Then he stood up. Come with me"): the dad rises from his chair and walks
   forward into a close-up on the line.
4. **Long corridor walks** ("He walked me to the air chamber"): small figures walking down a deep corridor toward the
   lens, the perspective lines pulling the eye.
5. Hands always busy: the protester holds the sign, the dad's hand is on the shoulder, the engineer holds tape.

## What the engine needs (scripts/blender/render_video.py + make_story.py; one helper each)
- **Travel**: an actor gets `to: [x, y]` (and `back: true` for the mayor). The body crosses the ground, faces the way
  it walks, legs and arms swing with a bob. Works for walking, a slow crawl (Pike) and step-leap (86-88).
- **Camera that leads or follows the walker**: the camera moves with the walker and ends on the storyboard framing
  (reference pattern 1). A doorway entrance uses a fixed camera inside the room (pattern 2).
- **Held props**: `hold: "magnifier" | "shovel" | "loaves" | "jar" | "tape" | "letter"`, fixed to the hand, so the prop
  moves with the arm.
- **Action loops**: shovelling (arms down and up with the shovel), knocking, writing the line, tipping the jar.
- **Pose changes during a shot**: sit -> stand, stand -> crouch (Mum on the step, Pike kneeling with the tape).
- **Walking crowds**: street and square extras walk past instead of standing (they can already walk; v1 used them only
  in the Sunday square).
- **Lund's dog trots** along the pavement (9, 53).

## Shots that change (beat -> what moves)
| Shot | Line | Movement |
|---|---|---|
| 4 | In this town, snow remembers every footprint | I walk down Frost Lane toward the lens, prints glowing behind me; neighbours walk past |
| 8 | The mayor walks ... backwards | the mayor walks backwards across the square to Dot's Doughnuts |
| 9 | Mr. Lund's dog goes on walks alone | the dog trots down the pavement alone |
| 10 | I shovel snow for coins | shovelling loop, snow flicking off the blade |
| 11 | Every coin goes in my sled jar | my hand drops a coin into the jar |
| 18 | She got home at six | Mum steps in through the front door toward the lens (doorway entrance) |
| 20 | She put fresh bread on the table | Mum carries the loaf in and sets it down |
| 23 | Then Constable Pike knocked | Pike walks up the path and knocks (knock loop) |
| 25 | He crawled down our steps with his magnifying glass | Pike crawls down the steps, the glass in his hand |
| 26 | "Star tread," he said | close on the glass in Pike's hand over the glowing star print |
| 30 | out at two and back at four | Pike walks the trail, pointing along it |
| 34 | I took Hugo's best street in November | I shovel; Hugo walks past glaring |
| 36-37 | everyone calls ... | townsfolk walking through the square |
| 44 | He let me go | I walk away from Pike, down the lane |
| 47 | Hugo found me at the pond | Hugo walks up to me along the bank |
| 52 | Mr. Lund next door is tall | Lund steps out onto his porch |
| 57 | Mum sat on the step and pulled off her taped boots | Mum sits down, then pulls at the boot |
| 60, 62 | I followed her prints ... through the sleeping town | I walk the glowing trail; the camera leads me (reference pattern 1) |
| 63 | She slipped round the back | Mum walks round the corner of the bakery |
| 64 | took two loaves | Mum lifts the loaves off the rack and carries them |
| 65 | and left a note under the till | her hand slides the note under the till |
| 70 | She'd been walking to work every night since | Mum walks the night street toward the lens |
| 72 | On Friday, Pike came back | Pike walks up Frost Lane |
| 73 | "A grown-up's stride ..." | Pike steps in through our front door (doorway entrance) |
| 79, 81 | Kids shovel the square / the whole town came | kids shovelling; townsfolk walking in to watch |
| 82 | Pike drew a line beside the trail | Pike walks backwards, drawing the line with his boot heel |
| 86-88 | Step. Leap. Step. Leap. | **fully animated** (zaiyh): 86 a long stride into the first print; 87 a real jump (crouch, take off, legs split in the air, land on the next print with a small snow puff and a dip); 88 step, leap again, the camera tracking beside me and the crowd turning to follow. The prints under me land exactly 1 m apart |
| 91 | Pike laid his tape | Pike kneels and pulls the tape out |
| 97 | I tipped my sled jar out | I tip the jar; coins slide out on the counter |
| 99-102 | Now I shovel the square ... Hugo showed up with his own shovel ... Neither did I | **shovels in hands the whole ending** (zaiyh; v1 had one loose shovel in 99 and none in 100-102): 99 I shovel (loop, snow flicking off); 100 Hugo walks in carrying his shovel on his shoulder; 101 we shovel side by side in step; 102 I keep shovelling, a small smile. Kids in 79 also hold shovels |
| 104-105 | Same shoe size ... | Mum and I walk side by side across the square at sunrise, toward the lens (the bookend) |

About 40 of 105 shots gain movement; the rest keep their faces and gestures.

## Fixes from the v1 review (score 66.6: measured 70.3, visual 58)
- Street cameras at chest height, not knee height (6, 10 and the lane wides).
- More medium shots: v1 was about 80 % close-ups. Most walking shots above are medium or full figure.
- Daytime snow sets washed out to white (11, 16, 69, "snow / deep / metre"): lower the snow brightness.
- Remove snowflakes right in front of the lens (oversized flakes in 60).
- Shake only on impacts (drop it on 1 and 68).
- Shot 14 (legs only) becomes Mum and me side by side, feet in frame.
- Mum's eyes visible in 15, 57, 63 (the frame cut them or the hair covered them).

## Order of work (after zaiyh approves this plan)
1. Engine: travel, lead camera, held props, action loops, mid-shot poses, walking crowds, trotting dog.
2. Test 4 shots as short clips (4, 25, 62, 104) and send them for review: no full render before that.
3. Storyboard again with the new staging, then the full render.
