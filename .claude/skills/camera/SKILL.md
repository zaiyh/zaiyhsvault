---
name: camera
description: Plans and places cameras for vertical Roblox story videos - what each shot must show, size, angle, composition, movement, cuts and shot order. Use in stages 3 and 6, or when a shot does not show the line, hides a face or prop, repeats, feels flat, sits in a wall or shows the back of a head. Replaces OSCam as the way to choose shots. Not for games.
---

# Camera

**Job:** each picture shows its line in half a second, and the next one gives the eye a reason to stay.

## What it must look like (the one place for camera rules; every number here is checked by a script)
| | Rule | Checked by |
|---|---|---|
| **Wides** | first wide is shot 1, 2 or 3; at least 20% of the shots; person 20-35% of the height, a place with depth behind; never 9 shots in a row without one | `plan_count.py`, `record.py` |
| **Full bodies** | at least 20%; person 45-65% | same |
| **Close-ups** | at most 15%, never three in a row; for peak lines only | same |
| **Size on the card is binding** | a shot may come out wider, never closer | `record.py` |
| **Every shot moves** | none under 3% of the frame a second; middle of the clip at least 8, aim 12-15 (Gneef 14.7; "still shots" in My Dad Is The Monster 5.1) | `record.py` |
| **Zooms in** (push) | at least 25% of the shots: 8-17% closer, 25% on a hit, 15-45% on a sign or clock | `cards.py`, `record.py` |
| **Pull-backs** (pull) | at least 10%: 15-35% wider. On a reveal, a joke's result, someone left alone, the end of a scene | same |
| **Sideways** (slide, arc, follow) | at least half the shots; an arc is 8-24 degrees round the person and ends on the face | same |
| **Rise or drop** | along anything tall, or down to a small thing | same |
| **Variety** | another direction than the shot before; never the same move three times running; lens turned 30 degrees or more on a cut inside one place | `cards.py`, `cam_dir.luau` |

Pushes combine: "push 12% + arc R". Even speed from the first frame to the last: no soft start, no stop before the cut.
**Which move:** talking = push + small arc. Sign, clock, note = plain push. Place or crowd = slide with something near passing the lens. Tall = rise or drop. Walking or running = follow. A turn in the story = pull, or a swing from the face to the thing.
zaiyh: "I got to have great close-ups and great wides"; "The camera pullbacks were not enough"; "a lot of the times you forget to do the wides [...] or you do no zooms".
A wide, full or close-up number may be broken when the story needs it: `BREAK <key>: <reason>` in `shots.md`, two at most, told to zaiyh with the rough cut.

## Principles
1. **Must-see first.** Each shot has one thing that must be seen. The camera exists to show that.
2. Staging and camera are one decision. A blocked view is a staging fault more often than a camera fault.
3. The first clear angle is not the best one. Compare several.
4. Three layers: something dark and near, the person, a bright end.
5. A cut changes size, side or place clearly. Two similar pictures in a row are a mistake.

## Method
1. From the plan row take: must-see, action, who looks where, size, light side.
2. Stage the action first and play it. Mark the frame where the idea is clearest.
3. **Look for candidates** with `ShotFinder` (`library/camera/ShotFinder.lua`). Give it the must-see things, the face and its direction, the size, the
   halo and the previous shot. It tries many positions, throws out any with a hidden or tiny must-see, a back of a head on a face line, or a lens near a wall,
   and scores the rest on size, separation, layers and difference from the last shot. It returns the best three.
4. **Look at all three as stills.** Choose with your eyes and write why in one line. The score never chooses.
5. No good candidate: move the actor, turn them, open the set or change the action. Do not accept the least bad.
6. Set the move: start and end both pass. Then look at first, middle and last frame.
7. Blind look: write what a stranger sees. Compare with must-see.
8. Lay the scene's stills in order. Check eye position across each cut, repeats and size changes.

**Starting points** (R6 is 5 studs tall, eyes about 4.5):
| Shot | Fills | Lens height | Use |
|---|---|---|---|
| wide | 20-35% of frame height | 2-3, or high for a map | where, how small, how many |
| full | 45-65% | 2.5-3 | action |
| waist | figure cropped at the waist | 3-3.5 | talk, reaction |
| insert | object 50-90% | whatever shows it | clue, contact |
| over shoulder | listener a dark edge, a quarter at most | 3.5 | power, geography |
| close | eyes to chin, whole head | eye level or just under | peak lines only |
A low lens looks up at people. Long lenses flatten: keep the head from looking bigger than the body. Vertical frame at a full shot is about 3.5 studs wide, so two
people go in depth or overlap, not shoulder to shoulder.

**Order inside a scene:** place, person, thing, reaction, consequence. Same place within a sentence. Cut on a word start or on an action.
**Opening:** frame 0 on the odd thing, rolled 10-20 degrees, level by frame 6. One sentence, one place.
Turn slowly enough to follow. Blend directions as yaw and pitch. How Gneef moves, shot by shot: `lab/reports/gneef-camera.md`.

## Examples
| | Entry | Why |
|---|---|---|
| Works | R14 | push through a ring: let in on a secret |
| Works | R23 | hunter's dark back, tiny lit runner: size and distance together |
| Works | R28 | geography first, power second |
| Works, ours | R40's framed wide | a private place made by the pillars |
| Works, ours | R42 | one-point hall, heroes on the centre line |
| Weak even there | R38 | subject leaves the frame for 1.5 s |
| Failed | R51 | a wide that shows ceiling and floor; he is 13% |
| Failed | R55 | lens inside a post on a spoken word |
| Failed | R58 | the key word arrives after the viewer gave up |

## Limits
ShotFinder is new and unproven until a real scene passes. It knows geometry, not beauty. `library/camera/OSCam.lua` stays only for playing old videos.
Hand placing is allowed when the three candidates are worse, with the reason written in the plan.

## When it goes wrong
"Doesn't show it": restage. "Boring": change size or height, not zoom. "Repeats": swap the side or the order. "Too close": the plan size is
binding; make the face read with light.

## Done when
Every shot passes the blind look on its first, middle and last frame; three candidates were seen for each hard shot; no neighbour repeats; every
set has a real wide.
**Tools:** `ShotFinder.lua`, `scripts/plan_count.py` (paper), `scripts/roblox/record.py --check-only` (the real cameras), `cut_scan.py`.
