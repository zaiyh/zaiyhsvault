---
name: vfx
description: Designs visual effects for Roblox story videos - magic, bursts, beams, impacts, fire, smoke, rain, transformations, glowing objects and atmosphere. Use when a shot needs an effect or when effects look goofy, cluttered, blobby or hide the people. Not for games.
---

# Visual effects

**Job:** an effect has an owner, a cause and a result, and never covers the story.

## Principles
1. Who made it, what does it touch, what is different afterwards?
2. Short and simple. Under a second, few shapes, then gone.
3. It lights what is near it.
4. The person stays the target, or the effect is the target. Not both.
5. Hide, show what is left, then show who: a reveal needs a gap.

## Method
1. Write three beats: gather, release, aftermath. Give each frames.
2. Choose the colour from the colour strip. One owner, one hue.
3. Build: one emit of 12-20 particles in two or three shapes, one ring or beam, one PointLight that rises in 2-3 frames and dies in about 0.4 s.
4. Bodies react: lean, hair and clothes push, shadows change.
5. Leave a mark: scorch, drips, scattered paper, a dimmed lamp.
6. Impact: dark beat, 1-2 white frames, then the result already moving. An effect placed under white frames is not seen; start it on the frame after.
7. Floating things: three at most, in a clear arc, one bright. Keep the face in the gap.
8. Check at 360 px wide: can you still see who and what?

**Fire and smoke:** ParticleEmitters with real textures and a small bright core. Never balls or cones. **Rain, dust, snow:** thin, mostly in the lit areas.
**Vanishing:** short white blinks, then small cubes that shrink. Do not fade a body.

## Ordinary shots too (zaiyh 2027-01-01: "we can add more effects to shots")
Effects are not only for magic. Plan one answer of the place to what happens, on every shot card: the crowd roars, so birds leave the roof and a gust takes the flags. In Old Souls nearly every shot has small bright dots
in the air, and feelings get a small drawn sign by the head (sweat drop, tears, notes). Helpers, in `projects/scaredy-cat/studio/acting.luau`, all pure functions of time so any frame can be filmed again:
`breeze(set, low, high, leaves, motes, gust)` swings every part called Flag, drops leaves, floats dust; `tears(r, i)` laughing tears; `flock(places, t0)` birds off a roof; `facekey(r, bright, colour)` one light per face.
Limit: one answer per shot, and nothing crosses the face the shot is about.

## Examples
| | Entry | Why |
|---|---|---|
| Works | R02 | the beam is a rail that takes the eye to its caster |
| Works | R34 | burst, streaks, a few crosses, gone by 0.9 s; it lights the robe |
| Works | R33 | white, an empty cloth, then the father |
| Works | R10 | darkness right before the glowing seam |
| Works, ours | R44, R49 | green appears only when the gem wakes; the star lights him |
| Failed | R59 | rings, plates and pans over both faces |
| Failed | Shield Summon's first fire | stacked balls read as blobs |

## Limits
Particles vanish behind any part, even clear glass, and beyond about 250 studs. Set each frame by hand (`TimeScale = 0`, manual emit) so a frame can be
re-recorded. Partial transparency on bodies and hair flickers. BillboardGuis come out turned 90 degrees in the recorder.

## When it goes wrong
"Goofy": fewer shapes, faster, better texture. "Can't see them": clear the face line. "Weak": darken before, react after; do not add particles.

## Done when
Owner, target and result are clear with no sound; the face is clear; it ends on time; it rerenders the same.
**Tools:** `workflow/engine.md` (Effects), `library/` effects.
