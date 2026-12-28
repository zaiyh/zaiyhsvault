---
name: lighting
description: Lights Roblox Studio sets for story videos - key, face light, backlit halo, dark shapes, night scenes, mood changes and per-set colour grade. Use in stage 4, for any shot that looks flat, muddy, too dark, burnt white, too orange or where the face is lost, and before touching the grade. Not for games.
---

# Lighting

**Job:** the light says where to look and how to feel. Light first, grade last.

## Principles
1. **Separation.** The person is clearly lighter or darker than what is directly behind them.
2. **One source the viewer can believe**, seen or implied: window, lamp, fire, star.
3. **Dark is a shape.** Light the face to a clear middle tone, then let areas around it fall dark. Everything half-dark is mud.
4. **Even light has no mood.** High ambient plus a bright room is our most common failure after darkness.
5. Skin keeps its colour. White skin has no expression.

**Start from** the night-room numbers and the flash recipe in the `scene-match` skill, then use the steps below to judge and correct.

## Method, on the raw still and before any grade
1. Turn every light off. Set ambient so shadows just hold detail. This is the base.
2. **Halo:** light the thing behind the acting spot (R16, R24).
3. **Key:** one main light, three-quarters from above and to one side, coloured by the source.
4. **Subject light:** a small light about 5 studs in front of the person, 2 up, 2 to the side, range 9, so it dies before the wall.
   zaiyh picked this ("STRONG ON CHARACTER"). Start at brightness 2, and lower it until skin keeps colour.
5. **Subtract:** turn off or dim every lamp that competes. Tone down pale walls and ceilings before adding light to the person.
6. Practicals: low (0.4-0.8), near-white if their range is big. Many orange lamps turn the whole set orange.
7. An object that glows also lights the person: a PointLight with it, in its colour.
8. **Greyscale test:** shrink to 120 px wide, grey. Point at the person within half a second. Fails: go back to 2 or 5, not to the grade.
9. Save as a mood per set. A beat with a different feeling gets its own entry. One change, one still.
10. Grade per set: small moves only. If the raw picture fails, no grade is allowed to rescue it.

**Night:** the face first, then a lit pool on the ground, then a lit window behind the head, then a sky a little lighter than the roofs.
Reference frames have about 14-19% near-black pixels. Star Gap had 34%. That number explains a fault; it does not prove quality.
**Day interior:** walls one step darker than skin, window side brighter, far side darker. Never white wall, white ceiling, pale floor together.

## Examples
| | Entry | Why |
|---|---|---|
| Works | R24 | runner before gold doors, the brightest plane, so the goal is clear |
| Works | R37 | two thirds black, faces still lit |
| Works | R15 | fire behind the walker makes the outline |
| Works, ours | R49 | the star is the light source; drop it about 30% for the fringe |
| Failed | R57 | key too strong: white faces, no expression |
| Failed | R60 | people dark against dark, many tiny lamps |
| Failed | R50, R51 | cream walls and ceiling brighter than the boy |

## Limits
Lighting is global, so moods switch per shot and need a few frames to settle. Studio's depth of field and blur break near characters: keep
off. A strong light near a white surface burns and cannot be fixed later. Particles do not light anything.

## When it goes wrong
"Too dark": raise the face and the pool, not ambient. "Too bright": lower ambient and walls. "Orange": whiten the lamps, not the tint.
"Flat": separation is missing. Fixed one thing and broke another three times: restage or move the acting spot.

## Done when
Greyscale test passes on every planned shot of the set; the source is believable; eyes readable at phone size; mood and grade saved per set;
raw and graded stills both kept.
**Status:** method is new and unproven as a whole. The subject light is proven (zaiyh's pick).
**Tools:** `<Video>Moods.lua`, `REC_SETGRADE`, `grade_frames.py`, `look_check.py` (diagnosis only), `workflow/recording.md`, `workflow/engine.md`.
