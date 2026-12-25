# Lamp Lane layout, measured against the Old Souls channel's town

zaiyh rejected the first street (2026-12-24): "the street is like super small... the houses are too close. There's no
type of like landscape to it. It's just houses. Please watch Old Souls for how they did their layout from cities,
streets." He also said: "Don't recycle sets unless the plot calls for it too. Let's try to be creative and different
in our builds."

## Where the reference is
The space-story Old Souls video has no town street (a plaza, a rocket pad, a roof at night). The town reference is the
channel's "Hexed" video: frames in `out/ref/deep_hexed/os_2fps/` (private, never committed). Frames used: 00008 (valley
from above), 00160 (two kids walking up a lane), 00011 (cottage and garden), 00017 (lamp street), 00020 (bridge),
00024-00028 (shop front), 00084 (square from above). Enough to lay out a street; no more needed for layout.

## What their town does (a character is 5 studs tall; sizes are read off the frames against a character)
| Thing | Old Souls town | Lamp Lane v1 (rejected) | Lamp Lane v2 |
|---|---|---|---|
| Lane width | about 3 characters wide, 14-16 studs | 14 road + 4 pavements | 16 cobbles + 4 verge each side |
| House front to house front | lane + gardens + water: 50 or more | 22 | 56 |
| Houses | detached, gaps as wide as a house | two unbroken terraces | detached, 14 + 7 wing on 36-stud lots |
| In front of a house | grass, planter, low stone wall, path | a step on the pavement | garden 16 deep, wall, gate, stepping stones, bed, one lived-in thing each |
| Ground in a lane shot | about half the frame, cobbles + grass | cobbles only | cobbles + verge + garden |
| Land | river in a valley, forest on both hillsides, stone bridge | none: blocks on stepped boxes | stream + bridge, forest ridge west, meadow hills east, knoll north, pond and oak on a green |
| Far end of the lane | another building 100+ studs off, trees over it | a wall of buildings | the lamplighter's works on the green, forest above it |
| Lamps | iron posts 2.5-3 characters tall along the lane | every 14 studs, 16 apart across | one at every gate: 36 apart along, 20 apart across |
| Other places | a square with a fountain, shop fronts with hanging signs | bakery on the corner | old town across the bridge: bakery, square, clock tower on its hill |

## What is ours, not theirs
Their town is a river valley of half-timbered wizard cottages. Ours is a brick and plaster lane where every gate has
its own streetlight, the lane ends at the lamplighter's works, and the old town with the dead baker's shop sits across
a stream. Method copied, design not.

## Files
`library/sets/lamp_lane/terrain.luau` (land), `build.luau` (lane, houses, gardens, lamps, bridge, bakery, works),
`landscape.luau` (forest, trees, hedges, old town, clock tower, moon), run in that order. Ground top is y 2.
House fronts at x = -28 / +28. Left: 1, 3, 5, 7, 9 at z 20, 56, 92, 128, 164. Right: 2..10 at z 36..180. Works at z 228.
`interiors.luau` still has the v1 positions (fronts at x -11, house 7 at z 59, works at z 168): not yet moved.

## Still open after the layout check (2026-12-24)
- Houses are plain boxes with a wing: need more shape (bay windows, dormers, varied roofs) before a look still.
- The old town across the stream is dark in the view from above.
- No cast, no moving things, no grade, no look numbers yet: nothing here is a look still.
