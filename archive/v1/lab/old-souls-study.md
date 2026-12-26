# Old Souls study: how it is shot, built and animated (2026-12-11)

**Measured in depth 2026-12-13: see lab/old-souls-deep-look.md (40 measures, ranked fixes; tool scripts/roblox/look_deep.py).**

**Picture-quality targets now come from three 1080p videos by the same creator (2026-12-13, "1080p references" in
lab/old-souls-deep-look.md).** old-souls.mp4 is 360p: its compression made it look softer, less grainy and fuller of
little lights than his real picture, and that pushed us to blur frames and use smooth plastic. Old Souls still sets
pacing, camera, shot mix and the eye check. His sets use real Roblox materials (slate, brick, fabric, metal).

The bar for every Roblox Studio video (zaiyh): sets, props, animation and camera must hold up next to Old Souls.
Measured from `reference videos/old-souls.mp4` (171.9 s, 178 shots) with a shot-by-shot camera tracker
(LK features + similarity fit per shot) and contact sheets of every shot. Techniques only, never his story or characters.

## Camera (measured)
- **Shot-size mix (counted 2026-12-13, ~150 shots, contact sheets out/ref/os_shots/):** wide/establishing ~25%, full figure in the set ~30% (lens low, often 3/4 back or side, foreground near the lens), waist-up medium ~20% (dialogue), prop inserts ~15%, true close-ups ~10% (peaks only: the watch, the shout). zaiyh: 'not too many close-up shots like the Bell video' - Name Bell was almost all mediums. Shots.lua: close() frames FULL figure by default, MED list for dialogue, TIGHT list for peaks.
- **Almost nothing is still.** 92 % of shots move; only 14 of 178 are static.
- **The default move is a slow push-in.** 60 % of shots push in, typically 15 %/s closer (quartiles 8 / 15 / 28 %/s).
  17 % pull out. Pans are small (median 2 % of frame width/s): the camera dollies in, it does not sweep.
- **Roll drift.** 21 % of shots roll during the shot, about 2.4Â°. Action shots whip harder: 10â€“14Â° roll plus fast zoom.
- **Cuts on words.** Median shot 0.95 s (quartiles 0.57 / 1.27 s). 17 % are under 0.4 s: one word per cut.
  The same setup is often cut into several word-long pieces, each a little further in (a jump-cut push).
- **Framing.** Tight, low, wide lens close to the subject. Faces fill a third of the frame in close-ups.
  Low angles looking up at characters, and a foreground object near the lens (cot rail, table, bush, door frame) for depth.
- **Walking shots.** The camera travels with the walkers (backwards in front of them, or beside them), so they stay
  the same size while the background slides. Foreground bushes pass across the lens.
- **Action.** Fast push or pull with a whip roll, motion blur on the fastest frames, speed-line overlays.

## Sets and city
- **A new set for almost every story beat.** Hospital nursery, birthday room, press crowd, space centre plaza,
  launch pad, station interior, office, airlock corridor, night street with a telescope. He builds a lot of sets.
- **Mixed sourcing.** Modern city pieces (glass-front office, tiled plaza, pines, lamp posts, parked cars) look like
  kits; airlocks, chambers and control rooms are part-built with signage decals ("CHAMBER 1", big painted numbers,
  gauges, warning stripes). Space shots use planet meshes on a star sky.
- **Dense close to camera, plain far away.** Detail sits where the lens is; the background is soft (depth of field)
  and carried by light: warm practical lights indoors, blue night with lit windows outdoors, hard sun by day.
- **Props everywhere.** Mugs, name plates, clocks, posters, bunting, cables. No bare surface in a close-up.
- **Crowds** are many avatars packed tight in the frame.

Sourcing rule (zaiyh): build sets and props ourselves by default to keep the quality. Use a Creator Store
set or model only when it already meets the Old Souls bar. Judge every set and prop against Old Souls before use.

## Characters and animation
- Classic R6 bodies, catalogue hair and clothes, bold face decals that swap for blinks, talking and emotion
  (crying, shouting, wide eyes).
- Walks have a big stride: legs and arms swing about 35â€“45Â°, the head turns toward the other speaker.
- Runs lean forward hard with a wide leg spread.
- Characters hold or drag each other (an arm around a shoulder, pulling someone along).
- Gestures are posed and held, never constant noodling.

## Post
- One-word white captions in the lower middle.
- Overlays added in editing: glows, sparkles, light streaks, impact rings, title cards, speed lines.

## What we change (plan)
1. **Camera rig script.** Every shot gets a push-in (default 15 %/s, eased), optional roll drift of 2â€“3Â°,
   and a "word cuts" mode that splits a shot into word-length pieces, each starting a little closer.
   Walk mode: the camera follows the actor's root at a fixed offset. Depth of field on.
2. **Sets per beat, built to the bar.** Part-built hero sets with decals for signage. Kit pieces only when
   they pass the bar. Dense foreground props, soft background.
3. **Animation.** Mixamo R6 set (`assets/mixamo/r6`, Studio folder `ReplicatedStorage.MixamoR6`) for idles, talking,
   reactions and walk. Hand-made moves for story-specific actions. Boost walk stride to the 35â€“45Â° swing.
4. **Lighting.** Warm practical lights, brighter grade, blue nights with lit windows (see the colour numbers in
   `Vault/Roblox Studio Test.md`).
5. **Post.** One-word captions, glow and speed-line overlays, motion blur on whip moves.

## Walk and run (2026-12-11, approved by zaiyh: "looks great")
- Mixamo Walking + Running (In Place) converted to R6; stride widened in the converter (walk 1.6x, run 1.2x) so legs/arms swing ~+-35-45 deg like Old Souls. Arms aim along the upper arm, legs blend thigh + hip-to-foot.
- Walk at ~3.6 studs/s, run at ~7. Cast rigs saved as stills are fully Anchored: unanchor all but HumanoidRootPart before animating.
- Studio render know-how is in lab/roblox-studio-know-how.md.

## How he records (checked 2026-12-11)
- Push-ins are real 3D camera moves in the engine, not editor zooms: foreground and background shift against each other (parallax) in every push-in checked.
- Almost no stutter: 7 held frames in 172 s, 30 fps. Background depth of field and strong warm bloom are in the picture itself.
- Most likely workflow: keyframed characters + camera inside Studio (Moon Animator style), played back and recorded live at 30 fps. Our choice: same idea - a scripted frame(t) camera played live in Studio and recorded at 30 fps, checked with a held-frame detector; any shot that stutters is re-recorded or rendered frame by frame.
- Detail bar (nursery, hospital, birthday shots): every surface near the lens carries props and signage (incubators with labels, monitors with readouts, wall pictures, bunting, cake, chairs), lights glow with bloom, background soft.
- zaiyh (2026-12-11): he makes his sets and props with AI and records takes, cutting when he needs to. Our method follows: sets and props from Studio's AI tools first (generate_scene for a set's layout, generate_mesh for props, generate_material for surfaces), hand-building only what AI gets wrong. Record one continuous take per set/camera move, then cut the takes to the words in the edit (his ~1 s shots and jump-cut push-ins are pieces of longer takes).

## His props and sets, frame by frame (2026-12-11, 48 frames across the whole video)
- Props are **clean, chunky and simple**: hospital beds, cribs, desks, chairs, a grandfather clock, lockers, valves, porthole
  doors. Mostly flat colours with smooth bevelled edges, **not** heavily textured. Our Blender props already match or
  beat his prop detail.
- **Story signs and decals everywhere**, and they carry the shot: "Welcome to the world Ivy / born at 9:41 PM", an ORBIT
  magazine cover, a "FIRST TO JUPITER" plaque, "CHAMBER 1", "BACKUP VALVE", a JAMES REED name plate, heart monitors
  with numbers, mission maps. Every set has 2-4 readable, story-specific signs.
- **Textured surfaces only where the floor or wall is big**: diamond-plate metal floors, brick pavers, wood floors.
  Walls are mostly plain painted colours.
- **The quality is the lighting and the lens**: warm golden key light with bloom, strong depth of field (backgrounds
  melt), one colour mood per set (gold office, red chamber, purple night, cold steel airlock), close and medium shots
  where the character fills the frame and props sit soft in the background.
- **Many different sets per video** (hospital, birthday, space station, space, town square, office, airlock, launch
  chamber), so his library is broad across genres and reused: offices, hospitals, homes and streets come back.
Lessons for us: (1) props simple and clean, which the Blender kit already does; (2) a sign and decal maker for
story text; (3) per-set colour mood plus DOF and bloom in Studio; (4) frame the character, not the props.

- On-screen text (measured 2026-12-12 frame by frame): one white word, hard switch on the word's first frame, no scale/fade/slide, never blank, same spot every shot. What made ours feel like it 'pops up and disappears' was size: Old Souls' x-height is 24 px (ascender 33) at 960 tall with a ~3 px outline, baseline 667; ours was 36. Use captionStyle 'oldsouls' in BlenderFinal props (src/remotion/Captions.tsx CAPTION_OLD_SOULS). Other on-screen text in Old Souls is in-world (birth cards, newspaper headline, watch reading 4:12), never overlaid.

## Picture quality pass (Well, 2026-12-13)
Measured on 123 framing-sheet frames against out/ref/q/os_*.png (look_metrics, medians):
- Before: sharpness 2.03x, detail 1.70x Old Souls: our Studio frames are crisper and busier (high-contrast wood/stone grain). A plain blur fixes sharpness but not detail.
- Fix (studio_rec.py polish v3, REC_SOFT=1 default): bilateral flatten (sigmaColor 0.25, sigmaSpace 8) then Gaussian 0.8 at 1080x1920. After: sharpness 0.92x, detail 1.07x, brightness 0.91x, black 0.93x: all in band.
- Blown whites (Gran's hair/poncho/arms) clip in Studio itself, before the look pass: a handheld lantern at brightness 1.6 one stud from the body, a desk candle at 1.8, and the lens fill light. Lantern 0.8 + dimmer neon glass, candle 1.0, room fill 0.4 with exposure 0.8. Old Souls lights flat: no strong light right next to a body.
- Trap: a metrics helper read an old frame folder for several rounds; always point it at the current sheet and check the frame count.
- Round 2 (same day, QA failed the first pass: whites still blobbed). The look pass cannot rescue a white that Studio already clipped. Fix in Studio: the room set is exposed under (exp 0) and its frames carry `lift=0.52` in the frame info, which studio_rec applies as a midtone gamma; the lens fill light, the shaft MoonGlow (1.4 -> 0.6), DoorSpill (1.1 -> 0.4) and the lantern (-> 0.35) were all lighting white surfaces a stud or two away. Low up-shaft face shots get their own +1.2 exposure.
- Final grade in polish (REC_BP 0.06, REC_GAMMA 0.85 after a global REC_LIFT 0.88): Old Souls is brighter AND has deeper blacks; a plain lift milks the blacks out. Soften Gaussian 0.8 -> 0.55. Result on 123 frames: sharpness 1.07x, detail 1.06x, brightness 0.86x, black 1.06x.
- Measure blown whites directly: % of pixels with min(RGB) >= 235. Old Souls frames: 0.1-0.5% (a few up to 5%).
- Round 3 (QA round 6 still saw flat white hair indoors). A raw frame (REC_POLISH=0) showed the hair WITH strand shading: my own gamma lifts were flattening it. Replaced every gamma lift with a shadow lift `a + s*a*(1-a)^2` (studio_rec.shlift: lifts darks/mids, leaves white alone). Studio Bloom 0.3 -> 0.08 (the orange halo). Home set exposed under with lift 1.3 like the room. Outdoor close shots of Gran get per-shot exposure trims (EXPO table). Final: sharpness 1.11x, detail 1.11x, brightness 0.96x, black 6.8% vs 8.6%.
- Check a "see-through" fault with a bright test block behind the part before believing it: Gran's sleeve was solid, the catalog shirt's sleeve print is just hazy.
- Always look at a raw frame before blaming Studio for a picture fault.

## Camera numbers re-measured + reference clips (2026-12-13, after The Well was scrapped)
- From out/ref/os_study/cam.json (139 shots): median shot 1.07 s (quartiles 0.75 / 1.57); 66% push in at median 17%/s
  (quartiles 9 / 28), about 19% closer per shot; 14% pull out; 11% static; roll > 2 deg on 20% of shots (median 5 deg).
- out/ref/os_clips/: 23 clips cut whole from his shots, one per shot type (establishing interior/exterior, two-shot
  dialogue, waist-up emotion, full figure in set with action, crowd, inserts of story props and signs, hand insert, walk
  through a door, corridor action, action whip, close-up peaks), with index.md. Shot lists point at these.
- What the sheets show every time: people big in the frame and doing something, warm or strongly coloured light per set,
  props crowding the frame edges, readable story text in the world, lens at chest height or lower.
