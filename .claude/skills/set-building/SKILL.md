---
name: set-building
description: Designs and builds environments, towns, rooms and hero props in Roblox Studio for story videos - layout, scale, world beyond the frame, lived-in dressing, prop quality, flicker prevention. Use in stage 4 or when a set looks empty, bland, cramped, unnatural or like a film set. Not for games.
---

# Set building

**Job:** places that belong to someone, laid out so the planned shots work.
**Works with:** `materials` (surfaces), `lighting`, `camera` (planned lenses).

## Principles
1. Layout before detail. Bad spacing cannot be dressed away.
2. A place answers: who uses it, what were they just doing, what did they leave behind?
3. Build for the planned lenses, plus what lies past each frame edge.
4. The set points at the person: lines, gaps and light lead to where they act.
5. Our dressing is already close to the reference. More props is rarely the fix. Fewer bright ones often is.

## Method
0. **Theme and reasons, on paper, before any model** (zaiyh, 2026-12-30: "do some real thinking on why for everything you place"). One line: what is this place, and what
   one big shape says so? That shape stands behind the person. Then a table: object | who put it there and why | what it does in the shot. No reason, no object. Things sit
   where their user needs them (lamps along the platform edge, benches facing the track); the middle stays free. Repeat one thing in a row rather than scatter five. One
   object may come back later changed (his suitcase, then his suitcase with nobody). One colour is kept for the danger. Example: `library/actions/acting-test/PLACES.md`.
1. List the shots in this set and mark each lens and acting spot on a plan.
2. Pick 2-4 index entries of the same kind of place. Write layout facts against a character's height: street width, gaps, what is in front of a
   building, how much ground shows, what closes the far end.
3. **Grey blocks and one R6 figure.** View from straight above and at eye level. Fix here.
4. Acting space: seats at least 4.5 studs apart centre to centre, aisle at least 5, a lens gap of 3 behind the camera spot.
5. Place the **halo** for the main acting spot: a door, window or lamp-lit wall at least 10 studs behind it.
6. Build walls and ceiling on every side. A wall removed for a lens hides only while the lens is outside it.
7. Beyond the frame: the next room, the street going on, land, water, a skyline.
8. Dress in three passes: what the place needs to work; three pieces of evidence of its owner; one secret for close shots (R41: an insult scrubbed out).
   **Then hold the wide against this list** (zaiyh 2027-01-01: "maybe something that he's doing that we're not"; counted on eight Old Souls outdoor wides). Take what the place has a reason for, usually four of the six:
   something strung or hanging overhead (6 of 8: flags, lights, wires, washing) · windows and lamps that glow, by day too (7 of 8) · one bright patch on the ground with darker edges (7 of 8) ·
   the place's name on a board (5 of 8) · something close to the lens at an edge or corner (4 of 8: leaves, washing, heads) · small things lying in the front third. Worked example: `school_ref.luau` in `projects/scaredy-cat/studio`.
9. Quiet the rest: anything bright or saturated away from the target is toned down or moved.
   Behind a head: one plain wall, or one shape repeated evenly, plus one calm band (hedge, lit wall). No window, flower or fence touching the face. Ground light and plain. (Trying this since 2026-12-30: zaiyh said his backgrounds are cleaner with less texture. Example `square()` in `library/actions/acting-test/acts.luau`.)
10. Life: smoke, a lit window with a figure, an animal, a half-finished job. Three per wide view.
11. Hero prop: silhouette part (handle, spout, rim), second material, stepped or bevelled ends, one readable detail. Close still at shot distance.
12. Raycast floor, ceiling and each wall. Seat every prop on the hit. Run `zfight_fix.py` on **this set's** folder.

**Towns:** fronts on one line facing the street with even gaps; houses differ, their placing does not wander. Nothing stands in the road.
Both sides built for the whole street. Ordinary people outnumber the cast.

**Cities (zaiyh, 2026-12-28):** a lived-in city, never a set that ends in grass. Build every direction a planned wide can see, with simple far buildings to a skyline, before dressing the
middle. One hero building has its own material; all others share one pale family and one dark accent, so people are the strongest colour. Put the shot beside Old Souls by day to check
crowding. Trees: `library/nature/real_*` (grown by `scripts/roblox/grow_trees.py`), never balls on a trunk. Keep new trees off any sightline the story needs. Streets are at least 16 studs between fronts (three people tall), pavement paler than road; check from above
before dressing, and walk every street at eye level for blank walls and cars inside buildings.

**Rejected models and looks:** read `workflow/rejected-models.md` first.
**Where models come from, in order:** `library/`, our own Blender build, Studio's mesh tool for background things, catalog. Meshy costs credits:
ask zaiyh first. Strip scripts from any store model. Everything reusable goes to `library/` with a picture and size.

## Examples
| | Entry | Why |
|---|---|---|
| Works | R14 | door ring in front, shelves in the middle, bright end: three layers |
| Works | R11, R12 | the map itself explains the story; each district is one colour |
| Works, ours | R41 after | pencil, crumbs, a smudge: the desk has a history |
| Works, ours | R42 after | the hall lines up on the heroes |
| Failed | Streetlight's first street | "super small... just houses": no land, tight gaps, wandering rows |
| Failed | R51 | the aisle leads to him, but ceiling and bare floor take most of the picture |
| Failed | R56 | the reveal is shown as pipes in an empty room |

## Limits
Terrain moves in 4-stud steps: use parts for clean edges. Real Glass tears what is behind it: use clear SmoothPlastic. Fire, smoke and dust
are ParticleEmitters, never stacked balls. Two parts sharing a face flicker even in the same colour.

## When it goes wrong
"Empty": add life and land, not furniture. "Bland": fix the hero props' silhouettes. "Too small": widen gaps and add depth past the frame.
"Cramped": remove, then respace. "Not the person": tone down the set.

## Done when
Grey layout, eye-level view, hero prop stills and look sample passed at full size; the person wins the greyscale test; flicker scan clean on
this set; reusable models stored.
**Tools:** `scripts/roblox/zfight_fix.py`, `library/sets/`, `workflow/engine.md`.
