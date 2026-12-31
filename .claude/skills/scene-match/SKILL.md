---
name: scene-match
description: The normal way to make a Roblox shot look and move like the reference (Old Souls) - solve the reference camera, build with Blender models in Studio, light from low ambient up, act from code, then compare frame by frame side by side. Use for every new set, first clip, hard shot, lighting setup or face, and whenever zaiyh says "like Old Souls", "Old Souls lighting", "the new way" or "match this". Not for games.
---

# Scene match

**Job:** our frame beside the reference's frame of the same kind, same second, until the difference is small and named.
**Why:** zaiyh, 2026-12-28, on the 4 s test: "this is the best thing you've done by far"; "the new norm".
**Works with:** `camera`, `lighting`, `set-building`, `characters`, `animation`, `vfx`. They say what is good; this says how to get there and check it.
**Code:** `library/scene-match/` (README there). It is plain code posing the rig. Big acting moments may come from Moon Animator instead (trial, `workflow/MASTER.md`).

## What to match, what never to copy
Match: lens, angle, body size in frame, light, contrast, colour, timing, softness, face proportions, how an effect rises and dies.
Never in a video: his story, characters, sets or props. `library/scene-match/example/` is a practice copy of two of his rooms. Take its code and its
generic models; do not put that scene in a video.

## Method
1. **Pick the reference seconds** for each hard shot (`library/references/index.md`). Pull 3-6 full frames: start, hit, settle.
2. **Solve its camera, do not guess it.** Read pixel positions of things of known size (R6 body, bed, crib, door), run
   `solve_camera.py points.json`. Good: under 1% of frame height, 4+ points. Three points give error 0 and mean nothing. Solve the start and end
   frame of a move; ease between them. Apply roll last and keep it: a few degrees of tilt is part of his look.
3. **Lay out from the solved camera.** Big shapes first; compare where edges land before any detail. Our own set keeps the same lens, height and distances.
4. **Models in Blender by script** (`props.py`): bevelled, one piece per material, real modelled ribs on cloth so light catches them. Studio gets
   colours and materials, no painted textures. Clear things are SmoothPlastic, not Glass.
5. **Light, in this order.** Everything off. Night clock, Brightness 0. Ambient low and warm. One shadowed SpotLight as key with a pale pool on
   the person. One warm light per wall that must read. Small shadowless fill. Then bloom low. Numbers below.
6. **Act from code.** `pose(shot, t)` places everything for one time: joints, face, lens, light, effect. Any frame can be redone alone. People walk, stop, stand and talk with `library/actions/Moves.lua`.
7. **Faces:** each eye and the mouth on its own plate lying on the head's curve. Proportions below. Turn the head 10-15 degrees to the lens.
8. **Compare:** `match.py ... stills faces`. Reference on top, ours below. Write the differences as a list, biggest first, fix them all, look again.
   Three to five rounds is normal. Change light and colour in rounds of their own.
9. **Record, then side by side** at normal and half speed: that is what zaiyh judges. Name what still differs.

## Starting numbers (from the test; adjust by eye against the frame)
| | Nursery, night | Laugh, close | Hospital |
|---|---|---|---|
| Clock / Brightness / Exposure | 0 / 0 / 0 | same | same |
| Ambient and OutdoorAmbient | 66,54,46 | same | same |
| Key spot (shadows on) | 1.5, range 44, angle 86, colour 255,222,182 | same | 0.55, range 30, angle 120, 255,222,178 |
| Wall light | 1.25, range 32, angle 70, 255,172,84 | same | glow under the panel 0.4, range 15, 255,200,140 |
| Fill, no shadows | 0.28, range 16 | same | 0.22, range 20 |
| Bloom | 0.35, size 22, threshold 1.9 | same | same |
| Tint | 255,245,224 | 255,214,138 | 255,242,219 |
| Contrast / Saturation | .12 / -.02 | .12 / .12 | .14 / .04 |

**The flash (this is most of the "Old Souls" hit):** brightness +.27 within 0.07 s, contrast and saturation drop together, tint goes near white, then
eases back over 0.6 s. The orb's own light jumps with it. Rays thin and fade by 0.5 s, one ring grows and fades by 0.6 s, 3 crosses. The next shot starts
still white and settles in 0.3 s.
**Hit on a body:** `exp(-5h) * cos(16h)`: jolt, overshoot, settle. Eyes change on the hit frame.
**Laugh kick:** one kick per 0.36 s, legs opposite, arms trail a little, head bobs at double speed.

**Face, in head widths:** eye gap .27, eye .125 x .17, smile .25 wide, laughing eye .2 wide, laughing mouth .34 x .19, face centre .09 above the middle of the head.

## Limits
- Models made from code live only while Studio is open. After reopening the place they are empty: run `build`, or `play()` rebuilds them.
- Never saves the place. zaiyh presses Ctrl+S.
- Still off in the test: hospital too yellow and bright (his is greyer, in shadow), laugh shot less orange, glass edges plainer, visitor's hair ribbed.
- Tested on one 4 s practice clip, not in a finished video. The five stops still apply; no reviewer agent unless zaiyh asks (2026-12-29).

## When it goes wrong
"Washed out": ambient and key down before anything else. "Face looks off": it floats on one flat plate, or sits at the edge of the head from this lens; see 7.
"A pose will not change": a played clip left values in `Motor6D.Transform`; make fresh joints. "Grid on the floor": two floors at the same height. "Orb is a mirror": Glass or
reflectance; use SmoothPlastic with a ForceField rim. "Everything drifted from the reference": camera solved from too few points.

## Done when
Side by side at phone size the two halves feel like the same film, and every remaining difference is written down.
