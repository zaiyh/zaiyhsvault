---
name: materials
description: Chooses and checks surfaces in Roblox Studio for story videos - clean detailed materials, texture scale, wear, edges, no grain, speckle or smear. Use in stage 4 or when a picture looks grainy, speckled, plastic, blurry, plain or cheap. Not for games.
---

# Materials

**Job:** surfaces that read at phone size, stay still in motion and never steal the eye.

## Principles
1. Clean and detailed: detail comes from shape, edges and a second material, not from noise.
2. Texture size matches the body. A plank is about a hand wide, not a hair and not a table.
3. Contrast belongs on the target. Big surfaces behind faces stay calm.
4. Sharp comes from the recording size. Blur filters make hair, cuffs and wood look like putty.

## Method
1. Give each set a short list: floor, wall, wood, metal, cloth, accent. Six is plenty.
2. Walls: one calm colour with modelled board lines, trims or skirting. Floor: textured. Props: chunky with bevelled edges.
3. Indoor wood uses the "Wood Floor MV" variant from `build/materials.luau`; it draws dark, so brighten its colour about 1.4x.
   The default Wood, WoodPlanks, Plaster and Fabric speckle on camera.
4. Wear goes where hands and feet go: handle, step, table edge. One place per object.
5. Keep one part of each hero prop darker and one lighter so its shape reads in greyscale.
6. Test still: Studio quality 21, recording size, real light. Open a 100% crop of wall, wood, cloth and hair.
7. Move the lens 0.3 studs and take a second still. A pattern that jumps will crawl in the video: bigger scale or smoother surface.
8. Reflections: keep low. Dark glossy things mirror the sky and turn blue.
9. Grade last, with texture blur off (`REC_SOFT=0`) and grain 0.

## Examples
| | Entry | Why |
|---|---|---|
| Works | R16 | grey marble and steel stay quiet; gold trim and orange hair carry the colour |
| Works | R26 | table, cups and notice are plain chunky shapes with clear edges |
| Works | R30 | pale flat ice makes the dark coat and hair a clean shape |
| Works, ours | R54's set | wood and painted boards are clean; the fault there is the arm, not the surfaces |
| Failed | Star Gap | "grainy": a small viewport scaled up and compressed twice |
| Failed | Memory Shop V1, first version | speckled wood, and a blur that made everything plain |
| Failed | The Well | smeared, crawling textures nobody saw on stills |

## Limits
Generated material variants have come out blank while their maps waited for moderation. Look at a still before building on one. Catalog clothes
and hair stay exactly as Studio wears them: no re-tinting.

## When it goes wrong
Grain: find out whether the raw frame has it. In the raw: material or viewport size. Only after grading: sharpening. Only in the phone copy:
compression. Smear: a blur setting. Plastic: missing edges and second material, not missing texture.

## Done when
100% crops of wall, wood, cloth, hair and hero prop are clean; the two-still test does not crawl; the person still wins in greyscale.
**Tools:** `build/materials.luau`, `scripts/roblox/review_sheet.py` detail pages, `workflow/engine.md`.
