---
title: Roblox Studio Test
tags:
  - test
  - roblox-studio
date: 2026-12-11
status: done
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
Run 2026-12-11 by Claude in zaiyh's place "3newwwww" (zaiyh: clear it and use it; the old contents were moved to
ServerStorage/OldWorkspace, not deleted). Saved to Roblox as place version 15. Stills: `studio/shots/`, assets: `studio/assets.md`.
About 40 Studio tool calls: 9 build scripts, 20 asset inserts, 9 screenshots.

**Built:** a crossing of two streets with zebra crossings and sidewalks, 10 different buildings (12 shop signs, awnings,
posters, planters, 241 lit windows), 24 streetlights, 7 parked cars, benches, bins, a bus stop, 4 strings of lights,
a hardware shop you can walk into, a ground-floor apartment behind glass (bed, sofa, TV, lamp, shelf, pictures),
10 real R6 avatars posed (hero and friend facing each other, walkers, a sitter, a pair talking, a shopper, one crossing).

| still | edge density |
|---|---|
| 1 wide street | 8.2 % |
| 2 medium, two talking | 5.0 % |
| 3 close-up over the friend's shoulder | 7.3 % |
| 4 inside the shop | 6.9 % |
| **mean** | **6.9 %** (Old Souls 7.6 %, Royals/Blender 3.3 %) |

(Same Canny measure as `scripts/qa_score.py`, on a 3:4 centre crop. Studio frames are aliased like the old Three.js
engine, so they get no Blender gain.)

**Judgement:**
- **Detail:** much closer to Old Souls than Royals. Free models bring brick, window frames, cars and shelves we would
  never model by hand. Gap on detail mostly closed.
- **Feels like a world:** yes on the street. String lights, lit windows, awnings, signs and parked cars read as a
  lived-in block at dusk, and the wide shot has depth like Old Souls' night streets. The shop interior is weak: one flat,
  evenly lit brick box with a few props. Old Souls rooms are fuller and lit from one side.
- **Characters:** they are the real thing (same avatars as the reference style), and limbs pose fine. Faces and the
  bobbing anime look of Old Souls still need expressions and animation, which stills cannot show.
- **Limits found:** `Lighting.Technology` cannot be set from a script, so the stills are NOT in Future lighting:
  zaiyh must set it in Properties. `.rbxl` save-to-file is a Studio menu action (File > Save to File As), not
  scriptable. Screenshots time out when several are taken at once. Studio stills are aliased, no motion blur or soft
  shadows: Blender still wins on render quality.
- **v2 pass (same day, zaiyh chose Studio-only over a Blender export):** `Lighting.Technology` no longer exists;
  its replacement `Lighting.LightingStyle = Realistic` (with PrioritizeLightingQuality) CAN be set by script, plus
  `settings().Rendering.EditQualityLevel = Level21`. Real shadows fixed most of the "grainy and blah". Shop restocked
  with part-built shelves of products, boxes and pendants, lit from one side; apartment got a normal TV, a sofa facing
  it, bookshelves, a desk, a kitchen and street light through the glass. Stills: `studio/shots/v2/` (full-size PNG).
  glTF export (File > Export as glTF) crashed Studio on the whole city and refuses other creators' meshes, so a
  Blender route would lose part of every free model. Place saved as Roblox version 18 and `studio/city-test.rbxl`.
- **Crash (2026-12-11):** the only Studio crash in a week: it died inside File > Export as glTF on the whole city,
  in a session that had been open for 49 h. Fixes: never export the whole city; restart Studio daily; the old avatars
  (ServerStorage/OldWorkspace, 22k parts) moved out to `studio/avatars-oldworkspace.rbxm`, so the place went from about
  64k to 41k objects (Roblox v19). Process Lasso only lowered Studio's priority (ProBalance); excluding it is zaiyh's to do.
- **Moving faces in Studio (proved 2026-12-11):** an EditableImage (AssetService:CreateEditableImage, then
  `Decal.TextureContent = Content.fromObject(img)`) shows on a face decal in edit mode with no upload. So the
  Blender engine's own frames (`assets/roblox/faces/<face>`, `__blink`, `__open` from make_anim_faces.py, deleted 2026-12-14) can be swapped
  on the head: blink every few seconds, `__open`/rest on the words.json timing. Getting the pixels in is the blocker:
  uploads and localhost HTTP both need a Studio setting (Assistant Settings > MCP Permissions: an approved upload
  folder, or 127.0.0.1 in the HTTP allowlist). Uploading as Image assets is the lasting route (works in playtest
  recordings too). **Working (same day):** zaiyh approved `assets/roblox/faces` for uploads; the Part86 trio was
  uploaded as Images (IDs in `studio/assets.md`) and a `FaceAnimator` Script on Milo blinks every 2.5-5 s and talks
  in bursts while his `Talking` attribute is on. Clip: `studio/clips/milo_face_talk_blink.mp4` (Studio video_capture
  in a playtest). Don't call ContentProvider:PreloadAsync in a server Script: it hung the script. Next: drive the
  mouth from words.json instead of random bursts. Avatars with a 3D face accessory (the Hero's "bighappyness") need their accessory texture swapped instead.
- **Verdict:** Studio + free models closes most of the world-detail gap in one session. The best mix is likely to
  build sets in Studio and render them in Studio (or export to Blender) with our camera rules.

- **Mixamo animations (2026-12-11).** 16 Mixamo clips (idles, talking, reactions, walk in place, sitting) converted to R6:
  `scripts/blender/mixamo_to_r6.py` (FBX to small JSON in `assets/mixamo/r6`) then `scripts/roblox/r6_anims_to_rbxm.py`
  (one binary .rbxm, uploaded as Model 129879089716357, inserted as `ReplicatedStorage.MixamoR6`). Open Cloud refuses
  .rbxmx models; .rbxm works. Friend's shoulder C0s are still bent from the old stills: reset them before playing animations.
  Not yet checked by eye in a playtest.
- **Old Souls study:** [[old-souls-study]] in `lab/old-souls-study.md`: push-ins on 60 % of shots, word cuts, sets per beat.
