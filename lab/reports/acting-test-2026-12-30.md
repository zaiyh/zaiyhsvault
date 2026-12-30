# Acting test: six Old Souls moments beside ours (2026-12-30)
Clip on the PC: `renders/anim-test/`. Code: `library/actions/acting-test/` (`run.py look <frames>`, `run.py record`, `compare.py`). Same action and same length, our people and sets.

| Moment | Movement in the picture, his / ours | Brightness, his / ours |
|---|---|---|
| Walk, arm on shoulder | 19.0 / 16.2 | 123 / 121 |
| Run | see note / 44.2 | 145 / 107 |
| Bang on glass | 4.2 / 7.1 | 74 / 75 |
| Shaking, something falls | 8.1 / 8.9 | 73 / 70 |
| Pain | 7.9 / 9.4 | 106 / 60 |
| Breaks down | 14.6 / 7.5 | 115 / 54 |

Run: his first count (14.9) included one frame of the next shot. Our number is high because the houses rush past close behind him, not because he acts more.

## Where ours falls short, biggest first
1. **The boy's fringe hides his face.** Terror, pain and the scream are half lost in four of six. His hair stops above the eyes, or leaves one side open.
2. **Too dark where it hurts most.** Pain and the breakdown have about half his brightness.
3. **Smaller shapes.** His legs open about 45 degrees each way, and in the run one big pose is held about 7 frames. Ours changes pose about twice as fast, so no single pose is read.
4. **Hands.** For pain he lifts both arms level so the two hands meet in front of the chest. Ours point down and read as folded arms.
5. **The lens in the breakdown.** His travels with Dad as he sits, then stops on the hands. Ours only drifts.
6. No sweat drop. He adds one for fear and pain; it reads at any size.

## What ours does well
The body goes into each hit on the glass and the glass cracks. The stool falls because he backs into it, and he turns to it. Dad squeezes, the boy looks up and his face changes.

## Not right yet in ours
The recorder's check flagged feet off the ground by up to 0.42 studs in 9 walk frames, 5 run frames and 2 of Dad's jog in the pain shot, and Dad is above the chair for the first 2 flagged frames of sitting down.

## Second round, same day
zaiyh: his wides and backgrounds are what make the clips better. All six restaged.

| Moment | Movement, his / ours | Brightness, his / ours | Near black %, his / ours |
|---|---|---|---|
| Walk | 19.0 / 9.2 | 123 / 149 | 13 / 5 |
| Run | 15.0 / 8.7 | 145 / 170 | 4 / 2 |
| Bang on glass | 4.2 / 4.8 | 74 / 100 | 7 / 5 |
| Shaking | 8.1 / 6.9 | 73 / 88 | 27 / 17 |
| Pain | 7.9 / 11.4 | 106 / 89 | 18 / 8 |
| Breaks down | 14.6 / 10.7 | 115 / 90 | 0 / 8 |

Changed: new hair (98588731108499) that leaves both eyes clear, on the practice boy only; lens further back; a pale square with one hedge and one repeated building; a plain wall for the run; a lit wall or window behind people indoors; a longer stride; a sweat drop; the lens follows Dad as he sits.
Still short of his: less movement in walk, run and breakdown; nothing big near the lens (his mug, his telescope); pain hands still point a little down; the boy covers part of Dad in the walk.
Feet: qa_check flagged 34 walk and 5 run samples, up to 0.54 studs. It measures the middle of the sole (`legGap` in `QA.lua`), which lifts when a stiff leg swings. acts.luau measures the lowest shoe corner at 0 in the walk and up to 0.1 in the run, and full-size crops show the shoe edge on the ground, so these are not floating feet. qa_check was not changed.

## Third round, same day
zaiyh: the hair, the scared faces, and wides with no props that do something; then "you just place random props" and "figure out what a theme is".
All six moved into one place, a small station with a train that takes whoever's name is on the ticket. Every object and its reason: `library/actions/acting-test/PLACES.md`.
A first version with a duck, barrels, a cake and a floor lamp was filmed and dropped before sending: each did something, none belonged.

| Moment | Movement, his / ours | Brightness, his / ours | Near black %, his / ours |
|---|---|---|---|
| Walk | 19.0 / 9.5 | 123 / 140 | 13 / 8 |
| Run | 15.0 / 13.3 | 145 / 126 | 4 / 21 |
| Bang on glass | 4.2 / 8.6 | 74 / 105 | 7 / 5 |
| Shaking | 8.1 / 12.8 | 73 / 90 | 27 / 17 |
| Pain | 7.9 / 16.7 | 106 / 95 | 18 / 15 |
| Breaks down | 14.6 / 11.7 | 115 / 91 | 0 / 19 |

Faces: `library/faces/Strong.luau`, drawn from measurements of 18 of his close-ups. A face needs its own warm light at night (spot 1.5 to 1.75, colour 255,230,204): without it the skin went grey and the expression was lost.
Still short of his: walk and breakdown move less; pain face a little darker; the breakdown's window is a flat yellow. Judged from stills and numbers, not watched as motion.
Feet: qa_check flagged 78 samples (40 boy, 38 Dad) in the full recording; same cause as round two was assumed, the lowest shoe corner measured 0 in the walk frames looked at.
