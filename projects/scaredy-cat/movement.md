# Movement round, s1-s10 (2026-12-31)

zaiyh: "The movement could be a lot more detailed [...] show like the fluidity movement of Old Souls and the rest of his stuff." Cameras stay as they are.

## What his movement does (hexed, ghost and skins read frame by frame, 23 rows; pictures only on the PC, `out/scaredy-cat/motion/`)
1. **The face goes first.** Eyes or mouth change 1-2 frames before the head; the head turns in about 5 frames; the hair swings in after it (Kit turning, skins 46.7 s).
2. **An arm dips before it rises**, gets there in about 4 frames, then creeps on and never locks (the coin, ghost 99.2 s).
3. **Body and arm do not arrive together.** The slide on the ice: arm up first, the whole body tilts after it, both come back at different times (ghost 142.3 s).
4. **One clear action per shot, small drift round it.** Many of his shots have people nearly still. More detail is not more waving.
5. **Faces change often**: a talking mouth every 2-4 frames, a blink, a tear or a sweat drop on top.
6. **Something answers the action**: sparks, hair, a second person, a crowd that moves by itself.
His files are 60 pictures a second (90% of the frames are new); ours are 30, zaiyh's choice of 2026-12-11. Part of "fluid" may be that. Not changed.

## Why ours looked stiff
One smooth curve moved every joint of a pose at once, `sin()` filled the rest, and the pose was then held.

## The tool
`flow()` and `trail()` in `studio/acting.luau`: a list of beats per joint, each with a wind-up, a swing past the mark and its own delay. Pure function of time.

## Plan per shot
| shot | the one action | goes first | follows | answers it |
|---|---|---|---|---|
| s1 | neighbour waves at a man who cannot wave back | her head finds him | arm dips, then waves; the wave dies when she sees the ice | the wasp swerves round his nose |
| s2 | dog scares the postman | his eyes, then head, find the dog | bag arm drops, chest back, arms up late, one foot catches him | letters leave the hand he throws up; dog lands with a dip |
| s3 | the frost climbs | hands try to shake it off, one stops, then the other | shoulders, then only the eyes still move | last letters land |
| s4 | the hat, the laugh, the ice bursts | his head thaws and laughs first | body, arms one after the other, he points | girl folds up laughing, dog tilts its head |
| s5 | the wasp lands on his nose | pupils | head stops, can tips late, shoulders rise, arm winds up | water spills, hat brim lags |
| s6 | nobody comes | - (he is ice) | sprinkler sweeps, flowers bend when the water passes | wasp |
| s7 | the bird lands on his hand | bird's head | body dips on landing, wings settle, it sings with its chest | flowers |
| s8 | three jokes fail | each stops at a different moment, eyes first | shoulders drop, then arms, then the prop | fish slides off, book sinks |
| s9 | capes come out down the row | the near mother shakes hers out | cloth swings after the hands, the child reaches | the next door starts a beat later |
| s10 | she pats the big dog | she looks at it before the hand goes | hand dips, pats twice, body leans in after | dog lowers its head into the hand, then wags |

## Shoes (2026-12-31, after "the character sliding around")
The study missed it: poses were compared, feet were not. `at()` turns and leans a body about its middle, so the shoes skate. Now everybody in s1-s10 stands on footprints (`plant`, `tread`, `walk` in `studio/acting.luau`) and `studio/feet.py` measures the slide: up to 7.1 studs before, .34 or less after. The rest of the video (s11 on) still uses `at()`: same change, scene by scene.
