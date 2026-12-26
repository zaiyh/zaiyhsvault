---
name: physical-contact
description: Stages hands, props and touch for blocky Roblox R6 characters in story videos - holding, picking up, handing over, writing, hugging, carrying, hitting, pressing. Use whenever a shot has a hand on something, or when hands miss, float, poke through, hide the prop or cover a face. Not for games.
---

# Physical contact

**Job:** the viewer believes the touch. R6 has no hand, so contact is **staged**, not modelled.
This was our most repeated fault: on Memory Shop 34, then 20, of 58 shots had a hand off its target.

## Principles
1. Show the **result** of contact, not the travel to it.
2. The object faces the lens. The arm comes from behind, below or beside it.
3. The body moves so the arm can reach. An arm is 2 studs long and only aims.
4. Never point an arm end at the lens, and never put an arm between the lens and the face or the object.
5. If the touch is the point, it gets its own insert.

## Pick one of six stagings
| Staging | Use for | How | Proof |
|---|---|---|---|
| **Shelf** | coin, key, pet, small thing | arm raised toward the lens, object lies on top of the arm end, 0.02 studs clear | R30 |
| **Screen** | letter, photo, book, plate, box | object in front hides the arm ends; face above it | R26, Memory Shop's note test |
| **Press** | bars, door, button, table, wall | arm end flat against the surface; cut in with it already there | R18 |
| **Overlap** | arm round a shoulder, hug, carry | the end disappears behind the other body | R21 |
| **Cut** | hit, catch, grab, handing over | wind-up, burst or cut on contact, then the result already happening | R29 |
| **Float** | magic things | it hovers near the arm and lights the person | R49 |

## Method
1. Say what must be seen: the object, the face, or both. Both means Screen, or two shots.
2. Choose the staging, then the camera side: opposite the arm, or in front of the person. From the side an R6 arm hides the work.
3. Place the **object** first, where the lens sees it. Then the body. Then the arm.
4. Run `Contact.solve` from `library/actions/Contact.lua`. It steps the body, aims the arm, and reports the gap. It **refuses** when the
   body would have to move more than allowed. Refused means restage, never "close enough".
5. Props: long things run along or behind the arm, tip touching its target. Nothing sticks out under the arm end like a loose bar.
6. When an object changes owner: cut on it. Before: A has it. After: B has it and A's arm is leaving.
7. Give the object weight: body leans away from a heavy one; it settles 2-4 frames after the arm stops.
8. Look at first, middle and last frame at full size, then in motion. Ask: what is it holding, and does it touch?

**Recipes.** *Writing:* lens straight down or over the shoulder on the page, the tool's tip on the paper, last fifth of the arm in frame; the paper may
slide while the arm stays. *Hug:* one kneels behind, both face the lens, arms round the sides; or seated side by side. A standing front hug hides both faces.
*Pick up:* object on the surface, cut on the bend, object on the arm. *Carry a person:* weight over the near arm, far arm hidden behind the back.
*Knock:* cut in on contact, two hits, sound carries it.

## Examples
Works: R06, R18, R21, R26, R29, R30. Mixed: R43 (good catch, but two arms point different ways). Failed: **R54** (cream arm covers the drawing, red bar
under its end), **R52** (arm swings over the coats to nothing), **R40** (both arms toward the lens hide both chests), **R48** (near arm crosses
the face: raise the far arm).

## Limits
`Contact.lua` is new and unproven until one pick-up passes in a real shot. A small gap number is not proof: the arm can touch and still hide the prop.

## When it goes wrong
Hand short: move the body or the object. Arm hides it: change side or staging. Prop looks loose: Shelf or Screen. Third try at one pose: stop,
pick another staging.

## Done when
A stranger names what is held and by whom from one frame; gap within 0.15 studs where contact is seen; object and face unobstructed; it holds in motion.
**Tools:** `library/actions/Contact.lua`, `scripts/roblox/overlap_check.py`.
