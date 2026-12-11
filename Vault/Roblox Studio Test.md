---
title: Roblox Studio Test
tags:
  - test
  - roblox-studio
date: 2026-12-11
status: ready
---

# Roblox Studio Test: build a city

Back to [[00 Start Here|Start Here]].

**Why:** Old Souls (the benchmark) looks like it was built in Roblox Studio from real models and avatars. Ours is built from
code shapes in Blender, with less than half the detail (edge density 3.3 % vs 7.6 %). zaiyh says its creator also uses
Claude. Test whether Claude + the Roblox Studio MCP closes the gap (zaiyh, 2026-12-11).

## Rules for this test
- Run from Claude Code on zaiyh's PC with the Roblox Studio MCP connected.
- Save the place file as `studio/city-test.rbxl` in this repo. Screenshots go in `studio/shots/`, half-size JPEG.
- Use free Creator Store / Toolbox models only, and note each asset ID in `studio/assets.md` so it can be credited.
- Keep usage low: build with a few big Luau scripts, not hundreds of single calls; take few screenshots.
- Commit and push when done, and save a one-line result in Graphify with `remember`.

## What to build
A busy city block where a story could happen. Follow [[lab/world-old-souls|World rules]]:
1. **Layout:** one main street with a crossing, sidewalks, 8–12 buildings of different heights and styles. No two the same.
2. **Lived in:** shop signs, awnings, streetlights, benches, bins, parked cars, a bus stop, posters, plants, string lights.
3. **Two interiors** you can see into: a small shop and an apartment room with furniture, a TV and a bed.
4. **Lighting:** evening, warm streetlights, lit windows, light fog in the distance. Use Future lighting.
5. **People:** 6–10 avatars standing, walking, sitting, talking. Two of them are the hero and their friend, posed facing each other.

## The comparison
Take 4 stills framed by [[lab/camera-old-souls|Camera rules]] (low angle, high 3/4, foreground object in the lens, person a third of the frame tall):
1. A wide of the street
2. A medium of the two characters talking
3. A close-up of the hero with something in the foreground
4. A shot inside the shop

Put them next to Old Souls frames and a Royals frame, then judge detail, "feels like a world", and characters.
Write the result below and tell zaiyh.

## Result
(not run yet)
